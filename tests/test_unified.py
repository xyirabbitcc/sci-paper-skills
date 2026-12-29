"""Exercise the downloadable and default-installed skill outside the source tree."""

from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from zipfile import ZipFile

from tools.build_reader import read_group

ROOT = Path(__file__).resolve().parents[1]
NAME = "sci-paper-skills"
ZIP = ROOT / "downloads" / (NAME + ".zip")


class UnifiedSkillTest(unittest.TestCase):
    def test_standalone_payload(self):
        with TemporaryDirectory() as tmp:
            with ZipFile(ZIP) as z:
                self.assertIsNone(z.testzip())
                paths = z.namelist()
                self.assertEqual(len(paths), len(set(paths)))
                self.assertTrue(all(p.startswith(NAME + "/") and ".." not in Path(p).parts
                                    for p in paths))
                z.extractall(tmp)
            folder = Path(tmp) / NAME
            self.assertEqual(list(folder.rglob("SKILL.md")), [folder / "SKILL.md"])
            entry = (folder / "SKILL.md").read_text(encoding="utf-8")
            self.assertIn("name: " + NAME + "\n", entry)
            self.assertIn("$" + NAME, (folder / "agents/openai.yaml").read_text(encoding="utf-8"))
            links = re.findall(r"\]\(([^)]+)\)", entry)
            for link in links:
                self.assertTrue((folder / link).is_file(), link)
            expected = {"SKILL.md", "agents/openai.yaml", "LICENSE", *links}
            self.assertEqual(set(paths), {f"{NAME}/{p}" for p in expected})
            for rel in expected:
                self.assertEqual((folder / rel).read_bytes(), (ROOT / rel).read_bytes(), rel)
            tasks = {k for f in (folder / "prompts").glob("*.md")
                     for k, title, text in read_group(f)[1]}
            self.assertEqual(tasks, {f"{g}{i:02}" for g in "RAWS" for i in range(1, 9)})
            self.assertTrue(tasks.issubset(set(re.findall(r"\b[RAWS]\d\d\b", entry))))
            paper = Path(tmp) / "paper"
            paper.mkdir()
            (paper / "main.tex").write_text(r"\documentclass{article}\begin{document}OK\end{document}")
            subprocess.run([sys.executable, str(folder / "skills/sci-preflight/scripts/tex_audit.py"),
                            "main.tex", "--json"], cwd=paper, check=True, capture_output=True)

    def test_default_install_matches_zip_and_protects_user_files(self):
        with TemporaryDirectory() as tmp:
            dest = Path(tmp) / "custom skills"
            command = [sys.executable, str(ROOT / "tools/install.py"), "--dest", str(dest)]
            subprocess.run(command + ["--dry-run"], cwd=tmp, check=True, capture_output=True)
            self.assertFalse(dest.exists())
            subprocess.run(command, cwd=tmp, check=True, capture_output=True)
            with ZipFile(ZIP) as z:
                installed = {p.relative_to(dest).as_posix(): p.read_bytes()
                             for p in dest.rglob("*") if p.is_file()}
                self.assertEqual(installed, {p: z.read(p) for p in z.namelist()})
            entry = dest / NAME / "SKILL.md"
            entry.write_text("local edits", encoding="utf-8")
            self.assertNotEqual(subprocess.run(command, cwd=tmp, capture_output=True).returncode, 0)
            self.assertEqual(entry.read_text(encoding="utf-8"), "local edits")
