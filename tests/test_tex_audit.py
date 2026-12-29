"""Black-box tests with isolated, synthetic manuscripts."""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / "skills/sci-preflight/scripts/tex_audit.py"


class TexAuditTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / "paper"
        self.root.mkdir()

    def write(self, filename, content):
        path = self.root / filename
        path.parent.mkdir(exist_ok=True, parents=True)
        path.write_text(content, encoding="utf-8")
        return path

    def audit(self, expected=0, entry="main.tex", *options):
        proc = subprocess.run(
            [sys.executable, str(SCRIPT), entry, "--json", *options],
            cwd=self.root, capture_output=True, text=True, timeout=15,
        )
        self.assertEqual(proc.returncode, expected, proc.stdout + proc.stderr)
        if expected == 2:
            self.assertIn("error:", proc.stderr)
            return
        self.assertNotIn(str(self.root), proc.stdout)
        report = json.loads(proc.stdout)
        self.assertEqual(report["entry"], entry)
        self.assertTrue(report["limits"])
        self.assertEqual(bool(report["findings"]), bool(expected))
        return report

    def test_reachable_sources_only(self):
        self.write("main.tex", r"""
\graphicspath{{unused/}{fig/}}
\Cref{tab:A,eq:B}\input{part/intro}
\citep[see][p. 2]{one, two}\cite{three}\nocite{*}
\bibliography{refs,other.bib}
\bibitem[Author]{three}
\end{document}
\input{obsolete}
""")
        self.write("part/intro.tex", r"\label{tab:A}\include{part/proof.tex}")
        self.write("part/proof.tex", r"\label{eq:B}\includegraphics[width=\linewidth]{response–curve}")
        self.write("refs.bib", "@article{one,\n title={One}\n}\n")
        self.write("other.bib", "@book(\n two,\n title={Two})\n")
        self.write("fig/response–curve.pdf", "")
        self.write("obsolete.tex", r"\label{tab:A}\ref{stale}")
        report = self.audit()
        self.assertEqual(report["files"], ["main.tex", "other.bib", "part/intro.tex",
                                            "part/proof.tex", "refs.bib"])

    def test_locations_and_keys(self):
        self.write("main.tex", "\\label{a}\n\\input chapter\n\\addbibresource{ref.bib}")
        self.write("chapter.tex", r"""% A comment
\label{a}
\eqref*{b}
\parencite[sec. 2]{ok,bad}
\includegraphics{missing}
""")
        self.write("ref.bib", "@article{ok,}\n% @article{bad,}\n")
        findings = self.audit(1)["findings"]
        self.assertEqual({(f["line"], f["code"]) for f in findings},
                         {(2, "duplicate-label"), (3, "undefined-reference"),
                          (4, "unknown-citation"), (5, "missing-graphic")})
        self.assertTrue(all(f["file"] == "chapter.tex" and f["severity"] == "error"
                            for f in findings))

    def test_masked_examples_and_escaped_percent(self):
        self.write("main.tex", r"""% \input{missing}
\verb|\ref{inline}| \verb*+\cite{inline}+
\begin{lstlisting}[language=TeX]
\input{missing}
\end{lstlisting}
\begin{verbatim*}\ref{ignored}\end{verbatim*}
\\% \ref{comment}
12\% \ref{visible}
""")
        findings = self.audit(1)["findings"]
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["line"], 8)
        self.assertIn("visible", findings[0]["message"])

    def test_unknown_expansion_is_not_a_missing_file(self):
        self.write("main.tex", r"\input{\pathPart intro}\ref{a}\includegraphics{\plot}")
        findings = self.audit(1)["findings"]
        self.assertTrue(all(f["severity"] == "review" for f in findings))
        self.assertEqual([f["code"] for f in findings].count("dynamic-argument"), 2)

    def test_conditional_file_is_for_manual_review(self):
        self.write("main.tex", r"\IfFileExists{alt.tex}{\input{alt}}{\input{basic}}")
        self.write("basic.tex", r"\label{only}")
        findings = self.audit(1)["findings"]
        self.assertEqual({f["code"] for f in findings}, {"conditional", "missing-input"})
        self.assertTrue(all(f["severity"] == "review" for f in findings))

    def test_inclusion_cycle_and_missing_files(self):
        self.write("main.tex", r"\input{nested}\input{absent}\bibliography{absent}")
        self.write("nested.tex", r"\input{main}")
        self.assertEqual({f["code"] for f in self.audit(1)["findings"]},
                         {"include-cycle", "missing-input", "missing-bibliography"})

    def test_symlinks_and_parent_traversal(self):
        outside = self.write("../outside.tex", r"\label{private}")
        self.write("main.tex", r"\input{../outside.tex}\input{link.tex}")
        try:
            (self.root / "link.tex").symlink_to(outside)
        except OSError:
            self.skipTest("Symlink creation unavailable")
        report = self.audit(1)
        self.assertEqual(report["files"], ["main.tex"])
        self.assertEqual([f["code"] for f in report["findings"]], ["outside-root"] * 2)
        self.audit(2, "link.tex")

    def test_explicit_root_and_missing_entry(self):
        self.audit(2)
        self.write("paper/entry.tex", r"\input{methods}")
        self.write("methods.tex", r"\label{valid}")
        self.audit(0, "paper/entry.tex", "--root", ".")
        self.audit(2, "methods.tex", "--root", "paper")


if __name__ == "__main__":
    unittest.main()
