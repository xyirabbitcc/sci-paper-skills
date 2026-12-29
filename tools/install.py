#!/usr/bin/env python3
"""Install the unified paper skill, install legacy modules, or package the skill."""

import argparse
import os
from pathlib import Path
import tempfile
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[1]
UNIFIED = "sci-paper-skills"
MODULES = {
    "sci-research": (("01-research.md",), ("literature.md", "theory.md", "design.md")),
    "sci-preflight": (("02-review.md", "03-writing.md", "04-submission.md"),
                      ("review.md", "presentation.md", "delivery.md")),
}
ARCHIVE = ROOT / "downloads" / (UNIFIED + ".zip")


def manifest(name):
    """Map each install path to a single source. Never copy the entire checkout."""
    combined = name == UNIFIED
    base = ROOT if combined else ROOT / "skills" / name
    files = {"SKILL.md": base / "SKILL.md", "agents/openai.yaml": base / "agents/openai.yaml",
             "LICENSE": ROOT / "LICENSE"}
    if combined:
        files["scripts/prompt.py"] = ROOT / "scripts/prompt.py"
    for module in (MODULES if combined else (name,)):
        folder = ROOT / "skills" / module
        prompts, guides = MODULES[module]
        prefix = f"skills/{module}/" if combined else ""
        for item in prompts:
            files[("prompts/" if combined else "references/") + item] = ROOT / "prompts" / item
        for item in guides:
            files[prefix + "references/" + item] = folder / "references" / item
        if module == "sci-preflight":
            files[prefix + "scripts/tex_audit.py"] = folder / "scripts/tex_audit.py"
    for src in files.values():
        if not src.is_file() or src.resolve() != src:
            raise ValueError(f"Missing or symlinked skill resource: {src}")
    return files


def package():
    """Create a repeatable archive with one skill folder and no developer files."""
    files = manifest(UNIFIED)
    ARCHIVE.parent.mkdir(exist_ok=True)
    if ARCHIVE.parent.resolve() != ARCHIVE.parent:
        raise ValueError("Expected a regular downloads directory")
    with tempfile.TemporaryDirectory(dir=ARCHIVE.parent) as folder:
        tmp = Path(folder) / ARCHIVE.name
        with ZipFile(tmp, "w") as archive:
            for path, src in sorted(files.items()):
                info = ZipInfo(f"{UNIFIED}/{path}")
                info.create_system = 3
                info.external_attr = 0o100644 << 16
                archive.writestr(info, src.read_bytes(), compress_type=ZIP_DEFLATED)
        tmp.replace(ARCHIVE)
    print("Packaged", ARCHIVE)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("skill", choices=[UNIFIED, *MODULES, "all"], nargs="?", default=UNIFIED,
                        help="Default: unified skill. 'all' installs both legacy modules.")
    parser.add_argument("--dest", type=Path, help="Parent directory of installed skill folders")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--pack", action="store_true", help="Build the unified ZIP without installing")
    args = parser.parse_args()
    if args.pack:
        if args.skill != UNIFIED or args.dest or args.dry_run:
            parser.error("Use --pack on its own.")
        package()
        return
    names = list(MODULES) if args.skill == "all" else [args.skill]
    home = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex")
    default = Path.home() / ".agents/skills" if args.skill == UNIFIED else home / "skills"
    root = (args.dest or default).expanduser().resolve()
    if root.is_relative_to(ROOT / "skills"):
        parser.error("Choose a destination outside this repository's skills folder.")
    plans = {}
    for name in names:
        if (root / name).exists() or (root / name).is_symlink():
            parser.error(f"Already exists, no files changed: {root / name}")
        try:
            plans[name] = manifest(name)
        except ValueError as exc:
            parser.error(str(exc))
    if args.dry_run:
        for name in names:
            print("Would install", root / name)
        return
    root.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=root, prefix=".skill-copy-") as tmp:
        for name, files in plans.items():
            for rel, src in files.items():
                target = Path(tmp) / name / rel
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(src.read_bytes())
        for name in names:
            (Path(tmp) / name).rename(root / name)
            print("Installed", root / name)


if __name__ == "__main__":
    main()
