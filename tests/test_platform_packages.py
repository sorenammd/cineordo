from pathlib import Path, PurePosixPath
import sys, tempfile, unittest, json, zipfile, re
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"scripts"))
from package_platforms import build, VERSION
from install_skill import install

class PlatformTests(unittest.TestCase):
    def test_archives(self):
        with tempfile.TemporaryDirectory() as d:
            outputs=build(Path(d))
            self.assertEqual(5,len(outputs))
            for path in outputs:
                with zipfile.ZipFile(path) as z:
                    self.assertIsNone(z.testzip())
                    self.assertTrue(all(not PurePosixPath(n).is_absolute() and ".." not in PurePosixPath(n).parts for n in z.namelist()))
                    if "modular" in path.name:
                        self.assertEqual(16,sum(n.endswith("/SKILL.md") for n in z.namelist()))
                        continue
                    directors=[n for n in z.namelist() if n.endswith("film-director/SKILL.md")]
                    self.assertEqual(1,len(directors)); root=directors[0].removesuffix("SKILL.md")
                    self.assertEqual(15,sum(n.startswith(root+"references/roles/") and n.endswith(".md") for n in z.namelist()))
                    self.assertIn(root+"assets/production-manifest.schema.json",z.namelist())
                    self.assertIn(root+"scripts/validate_manifest.py",z.namelist())
                    text=z.read(directors[0]).decode()
                    for ref in re.findall(r"\]\(([^)]+)\)",text):
                        if not ref.startswith("https:"): self.assertIn(root+ref,z.namelist())
                    if "plugin" in path.name:
                        m=json.loads(z.read("plugin.json"));self.assertEqual(VERSION,m["version"]);self.assertNotIn("mcp.json",z.namelist())
    def test_install_targets_and_collision(self):
        with tempfile.TemporaryDirectory() as d:
            for target, folder in [("claude-code",".claude"),("antigravity",".agents"),("codex",".agents")]:
                project=Path(d)/target;project.mkdir()
                dest=install(target,project,dry_run=True)
                self.assertFalse(dest.exists())
                self.assertEqual(project/folder/"skills/film-director",dest)
                self.assertEqual(dest,install(target,project))
                self.assertTrue((dest/"SKILL.md").is_file())
                with self.assertRaises(FileExistsError):install(target,project)

if __name__=="__main__":unittest.main()
