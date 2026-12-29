# SCI Paper Skills

**[Download the standalone skill](https://xyirabbitcc.github.io/sci-paper-skills/downloads/sci-paper-skills.zip)** · [SKILL.md](SKILL.md) · [Browse 32 prompts online](https://xyirabbitcc.github.io/sci-paper-skills/) · [中文手册](README.md) · [MIT License](LICENSE)

**Which sentence in your manuscript would a reviewer challenge first?**

`$sci-paper-skills` is a single Codex skill for research design, academic writing, mock peer review and submission checks. Describe your question or specify one of the 32 task IDs. The prompts and six reference guides are in Chinese. You can request feedback in English.

```text
Use $sci-paper-skills to compare each abstract claim in main.tex with the corresponding theorem or experiment. Cite the locations and suggest the smallest justified edit. Respond in English without changing files.
```

## Install and run

Unzip the standalone download. Place the whole `sci-paper-skills` directory under `~/.agents/skills/` or your project's `.agents/skills/`. Keep the supporting resources beside `SKILL.md`. Avoid double nesting and check any previous installation before replacing files.

Invoke `$sci-paper-skills` in Codex. For example, ask it to run A02 on your introduction or just return the A02 template. If it does not appear, restart your client. See the [Codex skills guide](https://developers.openai.com/codex/skills/).

## Start with one question

| Question | Prompt |
|---|---|
| Does prior work already establish my main result? | [R03 Check novelty](https://xyirabbitcc.github.io/sci-paper-skills/#R03) |
| Does the cited paper support this sentence? | [A02 Verify citations](https://xyirabbitcc.github.io/sci-paper-skills/#A02) |
| Does the abstract claim more than the evidence supports? | [A03 Compare claims across sections](https://xyirabbitcc.github.io/sci-paper-skills/#A03) |
| Can a counterexample satisfy every assumption? | [R06 Test a theorem](https://xyirabbitcc.github.io/sci-paper-skills/#R06) |
| Can I shorten the abstract while preserving assumptions and numbers? | [W01 Edit the abstract](https://xyirabbitcc.github.io/sci-paper-skills/#W01) |
| Are the equations, figures and cross-references ready to submit? | [S02 Review LaTeX and layout](https://xyirabbitcc.github.io/sci-paper-skills/#S02) |

> **Example review** Energy use fell from 102 to 101 kWh against a reference optimum of 100 kWh. Can the abstract claim 50% energy savings?
>
> Energy use fell by about 0.98%. The gap to the reference optimum fell by 50%. The algorithms also had different information about future jobs, so a fair comparison requires matching what each algorithm knew. [See the worked example in Chinese](examples/reviewer.md).

## Other ways to use the toolkit

**Browser.** Open the [online prompt library](https://xyirabbitcc.github.io/sci-paper-skills/) or follow a question above. Click 复制全文 to copy the full prompt and replace the placeholders marked 【】. For offline access, open [index.html](index.html) from the extracted source repository.

**From source.** Extract the [full repository](https://github.com/xyirabbitcc/sci-paper-skills/archive/refs/heads/main.zip). Run these commands from its root with Python 3.9+. Skip this step if you installed the standalone ZIP.

```sh
python3 tools/install.py --dry-run
python3 tools/install.py
```

The default installs one skill in `~/.agents/skills/`. Use `--dest` for another parent directory. Existing folders are preserved.

**Legacy modules.** Pass `sci-research`, `sci-preflight` or `all` to install the research module, submission module or both in `$CODEX_HOME/skills` or `~/.codex/skills`. The standalone skill runs independently of both modules.

## Prompt structure

Each prompt has eight fields. Role specifies the reviewer’s responsibility, Context identifies a likely error, and Task defines the decision. Supply the required input marked 必填 and any optional material marked 选填. Constraints set the limits of the analysis. Execution Protocol, Output Format and Quality Check specify how to perform, report and verify the work.

The unified skill includes R01–R08 for research, A01–A08 for review, W01–W08 for writing and S01–S08 for submission. For example, ask for `A02` to check each citation against the specific claim it supports. When requesting a review, identify your manuscript and the evidence available to the reviewer.

## Local checks

```sh
python3 skills/sci-preflight/scripts/tex_audit.py /path/to/main.tex --json
python3 tools/install.py --pack
python3 -B -m unittest discover -s tests -v
```

The checker examines literal source dependencies without executing TeX. Exit codes are 0 for no findings within scope, 1 for issues or items to review and 2 for usage errors. Manually check dynamic paths, rendered pages, source support and mathematical validity.

The skill needs suitable access for full-text searches, builds or online edits. Check the current submission rules for the specific journal and article type. Keep unpublished manuscripts and private review records out of public examples and issues.
