"""Check that the reader, CLI and installed skill deliver the same prompt."""

from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from zipfile import ZipFile

from scripts.prompt import lookup
if __package__:
    from .test_kit import Cards
else:
    from test_kit import Cards

ROOT = Path(__file__).resolve().parents[1]
NAME = "sci-paper-skills"


class PromptLookupTest(unittest.TestCase):
    def test_every_lookup_matches_rendered_copy(self):
        page = Cards()
        page.feed((ROOT / "index.html").read_text(encoding="utf-8"))
        self.assertEqual(len(page.cards), 32)
        for key, body in page.cards.items():
            with self.subTest(key=key):
                self.assertEqual(lookup(key), body)

    def test_extracted_cli_from_another_directory(self):
        with TemporaryDirectory() as tmp:
            with ZipFile(ROOT / "downloads" / (NAME + ".zip")) as archive:
                archive.extractall(tmp)
            cli = Path(tmp) / NAME / "scripts" / "prompt.py"

            def run(option):
                return subprocess.run([sys.executable, "-I", str(cli), option], cwd=tmp,
                                      capture_output=True, encoding="utf-8")

            listed = run("--list")
            self.assertEqual(listed.returncode, 0, listed.stderr)
            ids = [line.split()[0] for line in listed.stdout.splitlines()]
            self.assertEqual(ids, [f"{g}{n:02}" for g in "RAWS" for n in range(1, 9)])
            one = run("w01")
            self.assertEqual(one.returncode, 0, one.stderr)
            self.assertEqual(one.stdout, lookup("W01") + "\n")
            rejected = run("R00")
            self.assertEqual(rejected.returncode, 2)
            self.assertFalse(rejected.stdout)
            self.assertIn("--list", rejected.stderr)

    def test_missing_unrelated_group_and_duplicate_id(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "01-research.md"
            single = "# Design\n## R01 Question\n```text\nOriginal\n```\n"
            path.write_text(single, encoding="utf-8")
            self.assertEqual(lookup("R01", path.parent), "Original")
            with self.assertRaises(ValueError):
                lookup("../R01", path.parent)
            path.write_text(single + single, encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "duplicate"):
                lookup("R01", path.parent)
