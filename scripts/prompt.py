#!/usr/bin/env python3
"""Print a single research prompt, or list available IDs and titles offline."""

import argparse
from pathlib import Path
import re
import sys

LIBRARY = Path(__file__).resolve().parents[1] / "prompts"
GROUPS = {
    "R": "01-research.md",
    "A": "02-review.md",
    "W": "03-writing.md",
    "S": "04-submission.md",
}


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


def prompts(directory, groups):
    """Read only selected groups. Fail on ambiguous IDs rather than guessing."""
    seen = set()
    for prefix in groups:
        path = directory / GROUPS[prefix]
        for key, title, body in read_group(path)[1]:
            if key in seen or not re.fullmatch(prefix + r"[0-9]{2}", key):
                raise ValueError(f"{path.name}: invalid or duplicate prompt ID {key}")
            seen.add(key)
            yield key, title, body


def lookup(key, directory=LIBRARY):
    key = key.strip().upper()
    if re.fullmatch(r"[RAWS][0-9]{2}", key):
        cards = {k: body for k, _, body in prompts(directory, key[0])}
        if key in cards:
            return cards[key]
    raise ValueError(f"Unknown prompt ID {key!r}. Use --list for available IDs.")


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    mode = cli.add_mutually_exclusive_group(required=True)
    mode.add_argument("id", nargs="?", help="Prompt ID, such as W01")
    mode.add_argument("--list", action="store_true", help="List the ID and title of every prompt")
    args = cli.parse_args()
    try:
        if args.list:
            output = "\n".join(f"{k}  {title}" for k, title, _ in prompts(LIBRARY, GROUPS))
        else:
            output = lookup(args.id)
    except (OSError, ValueError) as error:
        cli.error(str(error))
    sys.stdout.buffer.write((output + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
