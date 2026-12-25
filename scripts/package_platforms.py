"""Build portable release archives without dependencies or network access."""
from pathlib import Path
import argparse, json, re, tempfile, shutil, zipfile

ROOT = Path(__file__).resolve().parents[1]
VERSION = "0.3.0"

def files(directory):
    return sorted(p for p in directory.rglob("*") if p.is_file() and "__pycache__" not in p.parts and p.suffix != ".pyc")

def write_zip(base, output, prefix=""):
    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED) as z:
        for p in files(base):
            z.write(p, prefix + p.relative_to(base).as_posix())
    with zipfile.ZipFile(output) as z:
        assert z.testzip() is None

def make_single(target):
    shutil.copytree(ROOT / "skills/film-director", target, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))

def build(out):
    out.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as td:
        base = Path(td)
        portable = base / "film-director"
        make_single(portable)
        write_zip(portable, out / f"film-director-claude-chatgpt-v{VERSION}.zip", "film-director/")
        # Native package uses standalone entry so it can be copied as one unit.
        for label, path in [("claude-code", ".claude/skills"), ("antigravity-codex", ".agents/skills")]:
            clone = base / label
            shutil.copytree(portable, clone / path / "film-director")
            shutil.copy2(ROOT / "LICENSE", clone / "LICENSE")
            write_zip(clone, out / f"film-studio-kit-{label}-v{VERSION}.zip")
        plugin = base / "plugin"
        shutil.copytree(portable, plugin / "skills/film-director")
        shutil.copy2(ROOT / "LICENSE", plugin / "LICENSE")
        shutil.copy2(ROOT / "plugin.json", plugin / "plugin.json")
        shutil.copytree(ROOT / "assets", plugin / "assets")
        write_zip(plugin, out / f"film-studio-kit-chatgpt-plugin-v{VERSION}.zip")
        # Canonical independent roles for advanced users.
        write_zip(ROOT / "skills", out / f"film-studio-kit-modular-skills-v{VERSION}.zip", "skills/")
        return sorted(out.glob(f"*-v{VERSION}.zip"))

if __name__ == "__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out",type=Path,default=ROOT / "dist")
    for archive in build(p.parse_args().out):print(archive)
