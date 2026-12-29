#!/usr/bin/env python3
"""Build the offline SCI Paper Skills reader from the Markdown prompt library."""

import argparse
from html import escape
from pathlib import Path
import re
import sys
from string import Template

HERE = Path(__file__).resolve().parent
if __name__ == "__main__" and not __package__:
    sys.path.insert(0, str(HERE.parent))

from scripts.prompt import read_group

FIELDS = (
    "Role", "Context", "Task", "Input", "Constraints", "Execution Protocol",
    "Output Format", "Quality Check",
)


def render_body(body):
    """Style field headings without changing the prompt's plain text."""
    parts = re.split(r"^# (.+)\n", body, flags=re.M)
    if parts[0] or parts[1::2] != list(FIELDS):
        return "", escape(body)
    fields = dict(zip(parts[1::2], parts[2::2]))
    preview = f'<p class="task">{escape(fields["Task"].strip())}</p>'
    prompt = "".join(
        f'<span class="field" data-name="{name}">'
        f'<strong># {name}</strong>\n{escape(content)}</span>'
        for name, content in fields.items()
    )
    return preview, prompt


def build(directory):
    tabs, sections, ids = [], [], set()
    for i, path in enumerate(sorted(directory.glob("*.md"))):
        group, cards = read_group(path)
        tabs.append(f'<button data-group="{i}" aria-pressed="false">'
                    f'{escape(group)} <span>{len(cards)}</span></button>')
        articles = []
        for key, title, body in cards:
            if key in ids:
                raise ValueError(f"{path.name}: duplicate prompt ID {key}")
            ids.add(key)
            preview, prompt = render_body(body)
            articles.append(
                f'<article id="{key}"><header><h3><a href="#{key}">{key}</a> '
                f'{escape(title)}</h3><button aria-label="Copy prompt {key}">'
                f'Copy prompt</button></header>{preview}<p class="hits" hidden></p>'
                f'<details><summary aria-label="Toggle prompt {key}">'
                f'<span>Show prompt</span><span>Hide prompt</span></summary>'
                f'<pre>{prompt}</pre></details></article>')
        sections.append(f'<section data-group="{i}"><h2>{escape(group)}</h2>'
                        + "\n".join(articles) + "</section>")
    if not ids:
        raise ValueError(f"No prompts found in {directory}")
    template = Template((HERE / "reader.html.in").read_text(encoding="utf-8"))
    return template.substitute(count=len(ids), tabs="\n".join(tabs),
                               sections="\n".join(sections))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="HTML destination")
    output = parser.parse_args().output
    if output.suffix.lower() not in {".html", ".htm"}:
        parser.error("Choose an .html output file")
    try:
        html = build(HERE.parent / "prompts")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(html, encoding="utf-8")
    except (OSError, ValueError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
