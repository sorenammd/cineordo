"""Explicit, local installation of the self-contained filmmaking skill."""
from pathlib import Path
import argparse, shutil, tempfile
from package_platforms import make_single

def install(target, project, global_scope=False, dry_run=False):
    if target == "claude-code":
        skills = Path.home() / ".claude/skills" if global_scope else project / ".claude/skills"
    else:
        skills = Path.home() / ".agents/skills" if global_scope else project / ".agents/skills"
    dest = skills / "film-director"
    if dest.exists() or dest.is_symlink():
        raise FileExistsError(f"Refusing to overwrite: {dest}. Review or move the existing copy first.")
    if dry_run:
        return dest
    with tempfile.TemporaryDirectory() as temp:
        source = Path(temp) / "film-director"
        make_single(source)
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copytree(source, dest)
    return dest

if __name__ == "__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", choices=["claude-code","antigravity","codex"])
    parser.add_argument("--project", type=Path, default=Path.cwd())
    parser.add_argument("--global",dest="global_scope",action="store_true")
    parser.add_argument("--dry-run",action="store_true")
    a=parser.parse_args()
    if not a.global_scope and not a.project.is_dir():
        parser.error("--project must be an existing directory")
    print(install(a.target, a.project.resolve(), a.global_scope, a.dry_run))
