"""Explicit, local installation of the self-contained filmmaking skill."""
from pathlib import Path
import argparse, shutil, tempfile
from package_platforms import make_single

def install(target, project, global_scope=False, dry_run=False):
    if target not in {"claude-code", "antigravity", "codex"}:
        raise ValueError("Unknown install target: " + target)
    base=(Path.home() if global_scope else Path(project)).resolve(strict=True)
    if not base.is_dir():raise ValueError("Project must be an existing directory")
    parts=(".claude" if target == "claude-code" else ".agents", "skills")
    skills=base
    for part in parts:
        skills=skills/part
        if skills.is_symlink() or (skills.exists() and not skills.is_dir()):
            raise ValueError(f"Refusing non-directory or symlink: {skills}")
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
    scope=parser.add_mutually_exclusive_group()
    scope.add_argument("--project", type=Path, default=Path.cwd())
    scope.add_argument("--global",dest="global_scope",action="store_true")
    parser.add_argument("--dry-run",action="store_true")
    a=parser.parse_args()
    if not a.global_scope and not a.project.is_dir():
        parser.error("--project must be an existing directory")
    print(install(a.target, a.project.resolve(), a.global_scope, a.dry_run))
