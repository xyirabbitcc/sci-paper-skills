#!/usr/bin/env python3
"""Read-only audit of literal LaTeX dependencies. Never runs TeX or project code."""

import argparse
import json
import re
import sys
from bisect import bisect_right
from pathlib import Path

LIMITS = [
    "Only reachable UTF-8 sources and common literal commands are checked. "
    "Paths are interpreted from the project root.",
    "No macro expansion, conditional evaluation, package search or build. "
    "Generated files, custom commands and external labels need manual review.",
    "This cannot verify mathematical claims, figure quality or citation support.",
]

# Consume escaped percent signs and line breaks before looking for comments.
SKIP = re.compile(
    r"\\(?P<literal>[%\\])|%[^\n]*"
    r"|\\verb\*?(?![A-Za-z])(?P<delim>[^\s])[^\n]*?(?P=delim)"
    r"|\\begin\s*\{(?P<env>verbatim\*?|Verbatim|lstlisting|minted|comment)\}"
    r"[\s\S]*?(?:\\end\s*\{(?P=env)\}|\Z)"
)
COMMAND = re.compile(r"\\([a-zA-Z@]+)\*?")
ARG = re.compile(r"(?:\s*\[[^\[\]]*\])*\s*\{([^{}]*)\}")
PLAIN_INPUT = re.compile(r"\s+([^\s{}\\]+)")
PATHS = re.compile(r"\s*\{((?:\s*\{[^{}]*\})+\s*)\}")
BIB_ENTRY = re.compile(
    r"^[ \t]*@(?!comment\b|string\b|preamble\b)[\w-]+\s*[{(]\s*([^,\s{}()]+)\s*,",
    re.IGNORECASE | re.MULTILINE,
)
REFS = set("ref pageref eqref autoref nameref vref cref cpageref labelcref".split())
CITES = set("cite citep citet citealp citealt citeauthor citeyear citeyearpar "
            "parencite textcite autocite footcite supercite nocite".split())
INPUTS = {"input", "include"}
BIBS = {"bibliography", "addbibresource"}
HANDLED = REFS | CITES | INPUTS | BIBS | {"label", "bibitem", "includegraphics"}
EXTENSIONS = ("", ".pdf", ".png", ".jpg", ".jpeg", ".eps", ".mps")


def mask(match):
    if match["literal"] == "%":
        return match[0]
    return re.sub(r"[^\n]", " ", match[0])


def literal(value):
    return value and not any(ch in value for ch in "\\#{}$\0~")


class Audit:
    def __init__(self, root):
        self.root = root
        self.files = set()
        self.findings = []
        self.active = set()
        self.labels, self.bibkeys = {}, {}
        self.references, self.citations = [], []
        self.graphics = []
        self.folders = {""}
        self.partial = False

    def report(self, loc, code, message, severity="error"):
        self.findings.append(dict(file=loc[0], line=loc[1], severity=severity,
                                  code=code, message=message))

    def lookup(self, name, loc, kind):
        """Reject escaping paths before opening anything, including symlinks."""
        folders = sorted(self.folders) if kind == "graphic" else [""]
        suffixes = EXTENSIONS if kind == "graphic" else ("",)
        if kind != "graphic" and not Path(name).suffix:
            suffixes = (".tex", "") if kind == "input" else (".bib", "")
        for folder in folders:
            for ext in suffixes:
                try:
                    path = (self.root / folder / (name + ext)).resolve()
                    if not path.is_relative_to(self.root):
                        self.report(loc, "outside-root", f"Refused {kind} outside project root")
                        return None
                    if path.is_file():
                        return path
                except (OSError, RuntimeError, ValueError):
                    self.report(loc, "unreadable-path", f"Cannot resolve {kind}", "review")
                    return None
        self.report(loc, "missing-" + kind, f"Cannot locate {name}",
                    "review" if self.partial else "error")
        return None

    def define(self, loc, key, table):
        if key in table:
            file, line = table[key]
            code = "duplicate-label" if table is self.labels else "duplicate-bibkey"
            self.report(loc, code, f"{key} first defined at {file}:{line}",
                        "review" if self.partial else "error")
        else:
            table[key] = loc

    def read(self, path, via=None, bib=False):
        if path in self.active:
            self.report(via, "include-cycle", "Recursive inclusion of an active file")
            return
        file = path.relative_to(self.root).as_posix()
        if file in self.files:
            if not bib:
                self.report(via, "repeated-input", f"Already scanned {file}", "review")
            return
        if len(self.active) >= 100:
            self.partial = True
            self.report(via, "depth-limit", "Include depth limit reached", "review")
            return
        try:
            source = path.read_text(encoding="utf-8-sig")
        except (OSError, UnicodeError) as exc:
            if via is None:
                raise ValueError("Cannot read the entry as UTF-8") from exc
            self.partial = True
            self.report(via, "unreadable-source", f"Cannot read {file} as UTF-8", "review")
            return
        self.files.add(file)
        starts = [0] + [m.end() for m in re.finditer("\n", source)]
        if bib:
            for m in BIB_ENTRY.finditer(source):
                self.define((file, bisect_right(starts, m.start(1))), m[1], self.bibkeys)
            return
        self.active.add(path)
        self.scan(SKIP.sub(mask, source), file, starts)
        self.active.remove(path)

    def scan(self, source, file, starts):
        for m in COMMAND.finditer(source):
            cmd = m[1].lower()
            loc = (file, bisect_right(starts, m.start()))
            if cmd == "endinput" or (cmd == "end" and source.startswith("{document}", m.end())):
                break
            if cmd in {"if", "ifx", "ifnum", "iftrue", "iffalse", "ifdefined",
                       "iffileexists", "ifthenelse", "ifcase", "ifcsname"}:
                self.partial = True
                self.report(loc, "conditional", "Check the active branch manually", "review")
                continue
            if cmd in {"includeonly", "externaldocument", "import", "subimport", "subfile"}:
                self.partial = True
                self.report(loc, "manual-dependency", f"Check \\{m[1]} manually", "review")
                continue
            if cmd == "graphicspath":
                paths = PATHS.match(source, m.end())
                names = re.findall(r"\{([^{}]*)\}", paths[1]) if paths else []
                if names and all(literal(p) for p in names):
                    self.folders.update(names)
                else:
                    self.partial = True
                    self.report(loc, "dynamic-path", "Check graphic search paths", "review")
                continue
            if cmd not in HANDLED:
                continue
            arg = ARG.match(source, m.end())
            if not arg and cmd == "input":
                arg = PLAIN_INPUT.match(source, m.end())
            if not arg or not literal(arg[1].strip()):
                self.partial = True
                self.report(loc, "dynamic-argument", f"Unresolved argument of \\{m[1]}", "review")
                continue
            value = arg[1].strip()
            if cmd == "includegraphics":
                self.graphics.append((loc, value))
            elif cmd in {"label", "bibitem"}:
                self.define(loc, value, self.labels if cmd == "label" else self.bibkeys)
            elif cmd in INPUTS or cmd in BIBS:
                for key in (value.split(",") if cmd in BIBS else [value]):
                    child = self.lookup(key.strip(), loc, "bibliography" if cmd in BIBS else "input")
                    if child is None:
                        self.partial = True
                    else:
                        self.read(child, loc, bib=cmd in BIBS)
            else:
                for key in map(str.strip, value.split(",")):
                    if cmd in REFS:
                        self.references.append((loc, key))
                    elif not (cmd == "nocite" and key == "*"):
                        self.citations.append((loc, key))

    def run(self, entry):
        self.read(entry)
        for loc, name in self.graphics:
            self.lookup(name, loc, "graphic")
        for items, known, code in [(self.references, self.labels, "undefined-reference"),
                                   (self.citations, self.bibkeys, "unknown-citation")]:
            for loc, key in items:
                if key not in known:
                    self.report(loc, code, f"No matching key found for {key!r}",
                                "review" if self.partial else "error")
        return dict(entry=entry.relative_to(self.root).as_posix(), files=sorted(self.files),
                    findings=self.findings, limits=LIMITS)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("entry", type=Path, help="Main .tex file")
    parser.add_argument("--root", type=Path, help="Project root (default: entry's directory)")
    parser.add_argument("--json", action="store_true", help="Print machine-readable results")
    args = parser.parse_args()
    try:
        root = (args.root or args.entry.parent).resolve(strict=True)
        entry = args.entry.resolve(strict=True)
        if not root.is_dir() or not entry.is_relative_to(root) or not entry.is_file():
            parser.error("Entry must be a regular file under the project root")
        result = Audit(root).run(entry)
    except (OSError, RuntimeError, ValueError):
        parser.error("Invalid root or unreadable entry. Provide a UTF-8 file under the project root.")
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print("Sources:", ", ".join(result["files"]))
        for item in result["findings"]:
            print("{file}:{line}: {severity} [{code}] {message}".format(**item))
        print("Findings:", len(result["findings"]))
        for note in LIMITS:
            print("Scope:", note)
    return int(bool(result["findings"]))


if __name__ == "__main__":
    sys.exit(main())
