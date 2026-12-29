# SCI Paper Skills

[中文手册](README.md) · [Browse 32 prompts](prompts/) · [Download ZIP](https://github.com/xyirabbitcc/sci-paper-skills/archive/refs/heads/main.zip) · [MIT License](LICENSE)

**Which sentence in your manuscript would a reviewer challenge first?**

Use two Codex skills for research design and mock peer review, or copy any of the 32 Chinese prompts for academic writing, citation verification and pre-submission checks. The toolkit includes an offline prompt reader and a read-only LaTeX checker. You can request feedback in English.

## Start with one question

| Question | Prompt |
|---|---|
| Does prior work already establish my main result? | [R03 Check novelty](prompts/01-research.md#r03-优先寻找能推翻创新性的文献) |
| Does the cited paper support this sentence? | [A02 Verify citations](prompts/02-review.md#a02-逐句核验引用的支持力度) |
| Does the abstract claim more than the evidence supports? | [A03 Compare claims across sections](prompts/02-review.md#a03-核查主张在各章有没有变强) |
| Can a counterexample satisfy every assumption? | [R06 Test a theorem](prompts/01-research.md#r06-寻找满足原假设的最小反例) |
| Can I shorten the abstract while preserving assumptions and numbers? | [W01 Edit the abstract](prompts/03-writing.md#w01-重写摘要并做信息守恒检查) |
| Are the equations, figures and cross-references ready to submit? | [S02 Review LaTeX and layout](prompts/04-submission.md#s02-latex公式与渲染终检) |

> **Example review** Energy use fell from 102 to 101 kWh against a reference optimum of 100 kWh. Can the abstract claim 50% energy savings?
>
> Energy use fell by about 0.98%. The gap to the reference optimum fell by 50%. The algorithms also had different information about future jobs, so a fair comparison requires matching what each algorithm knew. [See the worked example in Chinese](examples/reviewer.md).

## Choose a skill

| Start with | Use it to |
|---|---|
| [sci-research](skills/sci-research/SKILL.md) | Define a testable question, try to derive a claim from prior work, design a discriminating test and trace the evidence. |
| [sci-preflight](skills/sci-preflight/SKILL.md) | Review a manuscript against its actual assumptions, evidence, citations and target journal. Check the revision against the original findings. |

## Quick start

Download and extract the repository. Open [index.html](index.html) locally to browse or copy prompts without an account. The page runs offline. The prompts can also be read as Markdown under [prompts](prompts).

To install the skills, use Python 3.9+ from the repository root. No third-party packages are required.

```sh
python3 tools/install.py --dry-run
python3 tools/install.py
```

The installer uses `$CODEX_HOME/skills` or `~/.codex/skills`. Use `--dest` to select a different parent directory or pass one skill name to install only that skill. Existing copies are preserved. Reload your client and try either request in a manuscript workspace.

```text
Use $sci-research to challenge the novelty claim in my introduction. Try to derive it from the closest prior result. Tell me what would distinguish the two in a concrete experiment.
```

```text
Use $sci-preflight for a read-only review of main.tex and its supplement. Trace abstract claims to evidence. Separate proof gaps from counterexamples and wording problems. Respond in English.
```

## Prompt structure

Each prompt has eight fields. Role specifies the reviewer’s responsibility, Context identifies a likely error, and Task defines the decision. Supply the required input marked 必填 and any optional material marked 选填. Constraints set the limits of the analysis. Execution Protocol, Output Format and Quality Check specify how to perform, report and verify the work.

The installer bundles R01–R08 with `sci-research` and A01–A08, W01–W08 and S01–S08 with `sci-preflight`. For example, ask for `A02` to check each citation against the specific claim it supports. When requesting a review, identify your manuscript and the evidence available to the reviewer.

## Local checks

```sh
python3 skills/sci-preflight/scripts/tex_audit.py /path/to/main.tex --json
python3 -B -m unittest discover -s tests -v
```

The checker examines literal source dependencies without executing TeX. Exit codes are 0 for no findings within scope, 1 for issues or items to review and 2 for usage errors. Manually check dynamic paths, rendered pages, source support and mathematical validity.

The skills need suitable access for full-text searches, builds or online edits. Check the current submission rules for the specific journal and article type. Keep unpublished manuscripts and private review records out of public examples and issues.
