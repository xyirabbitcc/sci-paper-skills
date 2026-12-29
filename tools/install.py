#!/usr/bin/env python3
"""Install one or both skills without replacing an existing copy."""

import argparse
import os
from pathlib import Path
import shutil
import tempfile

SOURCE = Path(__file__).resolve().parents[1] / "skills"
LIBRARIES = {
    "sci-research": ("01-research.md",),
    "sci-preflight": ("02-review.md", "03-writing.md", "04-submission.md"),
}
SKILLS = tuple(LIBRARIES)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("skill", choices=SKILLS + ("all",), nargs="?", default="all")
    home = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex")
    parser.add_argument("--dest", type=Path, default=home / "skills",
                        help="Parent directory of the installed skill folders")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    names = SKILLS if args.skill == "all" else [args.skill]
    root = args.dest.expanduser().resolve()
    if root.is_relative_to(SOURCE.resolve()):
        parser.error("Choose a destination outside this repository's skills folder.")
    for name in names:
        folder = SOURCE / name
        if not (folder / "SKILL.md").is_file() or folder.is_symlink() or any(
                p.is_symlink() for p in folder.rglob("*")):
            parser.error(f"Expected an intact skill without symbolic links: {name}")
        extras = [SOURCE.parent / "LICENSE"] + [
            SOURCE.parent / "prompts" / item for item in LIBRARIES[name]]
        for path in extras:
            if not path.is_file() or path.is_symlink() or path.parent.is_symlink():
                parser.error(f"Expected a regular file: {path}")
        if (root / name).exists() or (root / name).is_symlink():
            parser.error(f"Already exists, no files changed: {root / name}")
    if args.dry_run:
        for name in names:
            print("Would install", root / name)
        return
    root.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=root, prefix=".skill-copy-") as tmp:
        for name in names:
            shutil.copytree(SOURCE / name, Path(tmp) / name,
                            ignore=shutil.ignore_patterns("__pycache__", "*.pyc", ".DS_Store"))
            target = Path(tmp) / name
            shutil.copyfile(SOURCE.parent / "LICENSE", target / "LICENSE")
            for item in LIBRARIES[name]:
                shutil.copyfile(SOURCE.parent / "prompts" / item, target / "references" / item)
        for name in names:
            (Path(tmp) / name).rename(root / name)
            print("Installed", root / name)


if __name__ == "__main__":
    main()
