#!/usr/bin/env python3
"""Build the offline SCI Paper Skills reader from the Markdown prompt library."""

import argparse
from html import escape
from pathlib import Path
import re
from string import Template

HERE = Path(__file__).resolve().parent


def read_group(path):
    lines = path.read_text(encoding="utf-8-sig").splitlines()
    if not lines or not lines[0].startswith("# ") or not lines[0][2:].strip():
        raise ValueError(f"{path.name}: expected a group title on line 1")
    cards = []
    pending = None
    fence = None
    for number, line in enumerate(lines, 1):
        if fence:
            if line.strip() == "```":
                if fence == "text":
                    body = "\n".join(lines[start:number - 1]).strip("\n")
                    if not pending or not body.strip():
                        raise ValueError(f"{path.name}:{start}: empty or unassigned prompt")
                    cards.append((*pending, body))
                    pending = None
                fence = None
        elif line.startswith("```"):
            start, fence = number, line[3:].strip() or "plain"
        elif line.startswith("## "):
            match = re.fullmatch(r"##\s+([A-Za-z]+\d+)\s+(.+)", line.rstrip())
            if pending or not match:
                raise ValueError(f"{path.name}:{number}: expected ## R01 Title and a text block")
            pending = match.groups()
    if fence or pending or not cards:
        raise ValueError(f"{path.name}: missing or incomplete prompt block")
    return lines[0][2:].strip(), cards


FIELDS = {
    "Role": "角色", "Context": "背景", "Task": "任务", "Input": "输入",
    "Constraints": "约束", "Execution Protocol": "执行步骤",
    "Output Format": "输出格式", "Quality Check": "质量检查",
}


def render_body(body):
    """Add visual labels without changing the prompt's plain text."""
    parts = re.split(r"^# (.+)\n", body, flags=re.M)
    if parts[0] or parts[1::2] != list(FIELDS):
        return "", escape(body)
    fields = dict(zip(parts[1::2], parts[2::2]))
    preview = f'<p class="task">{escape(fields["Task"].strip())}</p>'
    prompt = "".join(
        f'<span class="field" data-name="{FIELDS[name]}">'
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
                f'{escape(title)}</h3><button aria-label="复制 {key} 提示词">'
                f'复制全文</button></header>{preview}<p class="hits" hidden></p>'
                f'<details><summary aria-label="展开或收起 {key} 提示词">'
                f'<span>展开提示词</span><span>收起提示词</span></summary>'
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
