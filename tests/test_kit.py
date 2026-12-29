"""Offline smoke tests for the prompt reader and installer."""

from html.parser import HTMLParser
from pathlib import Path
from tempfile import TemporaryDirectory
import re
import subprocess
import sys
import unittest

from tools.build_reader import build, read_group

ROOT = Path(__file__).resolve().parents[1]
PROMPTS = ROOT / "prompts"


class Cards(HTMLParser):
    def __init__(self):
        super().__init__()
        self.cards = {}
        self.capturing = False

    def handle_starttag(self, tag, attrs):
        if tag == "article":
            self.key = dict(attrs)["id"]
        if tag == "pre":
            self.capturing = True
            self.cards[self.key] = ""

    def handle_data(self, data):
        if self.capturing:
            self.cards[self.key] += data

    def handle_endtag(self, tag):
        if tag == "pre":
            self.capturing = False


class ToolkitTest(unittest.TestCase):
    def test_prompt_structure(self):
        headings = ["Role", "Context", "Task", "Input", "Constraints",
                    "Execution Protocol", "Output Format", "Quality Check"]
        ids = set()
        for path in sorted(PROMPTS.glob("*.md")):
            for key, title, body in read_group(path)[1]:
                with self.subTest(prompt=key):
                    ids.add(key)
                    parts = re.split(r"^# (.+)\n", body, flags=re.M)
                    self.assertEqual(parts[0], "")
                    self.assertEqual(parts[1::2], headings)
                    fields = dict(zip(headings, map(str.strip, parts[2::2])))
                    self.assertTrue(all(fields.values()))
                    self.assertRegex(fields["Input"], r"^Required \[.+\]\nOptional \[.+\]$")
                    steps = re.findall(r"^(\d+)\. ", fields["Execution Protocol"], re.M)
                    self.assertEqual(steps[:3], ["1", "2", "3"])
        self.assertTrue({f"{g}{n:02d}" for g in "RAWS" for n in range(1, 9)} <= ids)

    def test_reader_preserves_every_prompt(self):
        saved = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertEqual(saved, build(PROMPTS))
        cards = Cards()
        cards.feed(saved)
        inputs = {key: text for path in PROMPTS.glob("*.md")
                  for key, title, text in read_group(path)[1]}
        self.assertEqual(cards.cards, inputs)
        self.assertGreaterEqual(len(inputs), 32)
        self.assertEqual(saved.count('class="field"'), 8 * len(inputs))
        self.assertEqual(saved.count('class="task"'), len(inputs))

    def test_english_reader_and_installation_links(self):
        page = build(PROMPTS)
        self.assertIn('<html lang="en">', page)
        self.assertIn("downloads/sci-paper-skills.zip", page)
        self.assertIn("blob/main/SKILL.md", page)
        self.assertEqual(page.count('aria-label="Copy prompt '), 32)
        self.assertEqual(page.count('aria-label="Toggle prompt '), 32)
        for path in PROMPTS.glob("*.md"):
            for key, _, _ in read_group(path)[1]:
                self.assertIn(f'aria-label="Copy prompt {key}"', page)
                self.assertIn(f'href="#{key}"', page)

    def test_reader_rejects_duplicate_id_and_escapes_markup(self):
        with TemporaryDirectory() as tmp:
            sample = "# Tips\n## R01 Check\n```text\n<script>1</script>\n```"
            (Path(tmp)/"a.md").write_text(sample, encoding="utf-8")
            self.assertNotIn("<script>1</script>", build(Path(tmp)))
            (Path(tmp)/"b.md").write_text(sample, encoding="utf-8")
            with self.assertRaises(ValueError):
                build(Path(tmp))

    def test_install_and_preserve_existing_copy(self):
        with TemporaryDirectory() as tmp:
            dest = Path(tmp) / "space in path"
            cmd = [sys.executable, str(ROOT/"tools/install.py"), "all", "--dest", str(dest)]
            subprocess.run(cmd+["--dry-run"], check=True, capture_output=True)
            self.assertFalse(dest.exists())
            subprocess.run(cmd, check=True, capture_output=True)
            for name in ("sci-research", "sci-preflight"):
                self.assertEqual((dest/name/"SKILL.md").read_bytes(),
                                 (ROOT/"skills"/name/"SKILL.md").read_bytes())
                self.assertTrue((dest/name/"agents/openai.yaml").is_file())
                self.assertEqual((dest/name/"LICENSE").read_bytes(), (ROOT/"LICENSE").read_bytes())
                for path in PROMPTS.glob("*.md"):
                    copy = dest/name/"references"/path.name
                    if path.name.startswith("01-") == (name == "sci-research"):
                        self.assertEqual(path.read_bytes(), copy.read_bytes())
                    else:
                        self.assertFalse(copy.exists())
            local = dest / "sci-preflight" / "SKILL.md"
            local.write_text("local copy", encoding="utf-8")
            self.assertNotEqual(subprocess.run(cmd, capture_output=True).returncode, 0)
            self.assertEqual(local.read_text(encoding="utf-8"), "local copy")


if __name__ == "__main__":
    unittest.main()
