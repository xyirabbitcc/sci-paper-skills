# SCI Paper Skills

[中文手册](README.md) · [MIT License](LICENSE)

Two independent research skills, 32 Chinese prompts, an offline prompt reader and a read-only LaTeX checker. The materials focus on matching claims to evidence in theory, engineering and empirical studies. The prompts and reference guides are written in Chinese. Ask for a response in your preferred language.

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
