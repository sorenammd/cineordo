"""Build portable release archives without dependencies or network access."""
from pathlib import Path
import argparse, json, re, tempfile, shutil, zipfile

ROOT = Path(__file__).resolve().parents[1]
VERSION = "0.2.0"

def files(directory):
    return sorted(p for p in directory.rglob("*") if p.is_file() and "__pycache__" not in p.parts and p.suffix != ".pyc")

def write_zip(base, output, prefix=""):
    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED) as z:
        for p in files(base):
            z.write(p, prefix + p.relative_to(base).as_posix())
    with zipfile.ZipFile(output) as z:
        assert z.testzip() is None

def make_single(target):
    shutil.copytree(ROOT / "skills/film-director", target)
    roles = target / "references/roles"
    roles.mkdir()
    for skill in sorted((ROOT / "skills").glob("film-*")):
        if skill.name == "film-director": continue
        text = (skill / "SKILL.md").read_text()
        text = re.sub(r"^---\n.*?\n---\n+", "", text, count=1, flags=re.S)
        text = text.replace("../film-director/assets/", "../../assets/")
        text = text.replace("../film-director/references/", "../")
        text = text.replace("skills/film-director/scripts/validate_manifest.py", "../../scripts/validate_manifest.py")
        text += "\n\nPaths in this role are relative to this file; the director skill root is two levels above.\n"
        (roles / (skill.name + ".md")).write_text(text)
    director = target / "SKILL.md"
    text = director.read_text()
    text = text.replace("Use all relevant", "Use all relevant")
    text = text.replace("# Film Director — preproduction supervisor", "# Film Director — portable preproduction supervisor\n\nThis standalone skill includes all 15 specialist roles as local reference files. Read only the roles needed, using the links below; do not assume separately installed skills are available. All paths below are inside this skill.")
    for p in sorted(roles.glob("*.md")):
        text = text.replace(f"`{p.stem}`", f"[{p.stem}](references/roles/{p.name})")
    text += "\n\n## Specialist role index\n" + "\n".join(f"- [{p.stem}](references/roles/{p.name})" for p in sorted(roles.glob("*.md"))) + "\n"
    text += "\nIf available, run the bundled validator at `scripts/validate_manifest.py` using the actual skill root and the manifest path. If no shell or filesystem is available, produce a draft and label mechanical checks unrun. Never claim a clean test without observing it.\n"
    director.write_text(text)
    shutil.copy2(ROOT / "LICENSE", target / "LICENSE")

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
        manifest = {
            "$schema": "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json",
            "name": "film-studio-kit",
            "version": VERSION,
            "description": "Writer-led film preproduction, character continuity, shot planning, audio and production QA.",
            "repository": "https://github.com/sorenammd/film-studio-kit",
            "license": "MIT",
            "extensions": {"com.openai": {"interface": {
                "displayName": "Film Studio Kit",
                "shortDescription": "Plan films and AI video before generation.",
                "longDescription": "One director skill with fifteen specialist roles, templates and a local manifest validator.",
                "developerName": "Film Studio Kit contributors",
                "defaultPrompt": ["Use film-director. Interview me as the screenwriter before drafting a production plan."],
                "category": "Productivity"
            }}}
        }
        (plugin / "plugin.json").write_text(json.dumps(manifest, indent=2) + "\n")
        write_zip(plugin, out / f"film-studio-kit-chatgpt-plugin-v{VERSION}.zip")
        # Canonical independent roles for advanced users.
        write_zip(ROOT / "skills", out / f"film-studio-kit-modular-skills-v{VERSION}.zip", "skills/")
        return sorted(out.glob(f"*-v{VERSION}.zip"))

if __name__ == "__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out",type=Path,default=ROOT / "dist")
    for archive in build(p.parse_args().out):print(archive)
