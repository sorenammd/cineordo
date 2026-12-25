"""Build portable release archives without dependencies or network access."""
from pathlib import Path
import argparse, json, re, tempfile, shutil, zipfile

ROOT = Path(__file__).resolve().parents[1]
VERSION = json.loads((ROOT / "package.json").read_text(encoding="utf-8"))["version"]

def reject_symlinks(directory):
    for p in [directory, *directory.rglob("*")]:
        if p.is_symlink():raise ValueError(f"Refusing source symlink: {p}")

def files(directory):
    reject_symlinks(directory)
    return sorted(p for p in directory.rglob("*") if p.is_file() and "__pycache__" not in p.parts and p.suffix != ".pyc")

def write_zip(base, output, prefix=""):
    with zipfile.ZipFile(output, "x", compression=zipfile.ZIP_DEFLATED) as z:
        for p in files(base):
            z.write(p, prefix + p.relative_to(base).as_posix())
    with zipfile.ZipFile(output) as z:
        assert z.testzip() is None

def make_single(target):
    reject_symlinks(ROOT / "skills/film-director")
    shutil.copytree(ROOT / "skills/film-director", target, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))

def build(out):
    # Fail before copying or opening archives; never replace an existing artifact.
    for source in [ROOT / "skills", ROOT / "assets", ROOT / "plugin.json", ROOT / "LICENSE", ROOT / ".claude-plugin", ROOT / ".antigravity-plugin"]:
        reject_symlinks(source)
    if out.exists() and any(out.glob(f"*-v{VERSION}.zip")):
        raise FileExistsError("Versioned archives already exist; choose a fresh output directory")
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
        for label, manifest in [("claude-code", ".claude-plugin/plugin.json"), ("antigravity", ".antigravity-plugin/plugin.json")]:
            native = base / (label + "-plugin")
            shutil.copytree(portable, native / "skills/film-director")
            destination = native / manifest if label == "claude-code" else native / "plugin.json"
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / manifest, destination)
            shutil.copy2(ROOT / "LICENSE", native / "LICENSE")
            shutil.copytree(ROOT / "assets", native / "assets")
            write_zip(native, out / f"film-studio-kit-{label}-plugin-v{VERSION}.zip")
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
