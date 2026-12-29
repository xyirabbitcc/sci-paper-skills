# SCI Paper Skills

[Download the standalone skill](https://xyirabbitcc.github.io/sci-paper-skills/downloads/sci-paper-skills.zip) · [View SKILL.md](SKILL.md) · [Browse 32 prompts](https://xyirabbitcc.github.io/sci-paper-skills/) · [MIT License](LICENSE)

**Which sentence in your manuscript would a reviewer challenge first?**

`$sci-paper-skills` is a Codex skill for research design, academic writing, mock peer review and journal submission. It includes 32 English prompts, six reference guides and a read-only LaTeX checker. Describe the decision you need to make, or choose a task by ID.

```text
Use $sci-paper-skills to check each claim in the abstract of main.tex against the corresponding theorem or experiment. Give the location, evidence and smallest justified revision for each overstatement. Leave my files unchanged.
```

> **Example review** A scheduling algorithm uses 101 kWh instead of 102 kWh. The reference optimum is 100 kWh. Can the abstract claim 50% energy savings?
>
> Energy use fell by about 0.98%. The gap to the reference optimum fell by 50%. The algorithms also had different information about future jobs, so the comparison cannot isolate the effect of the scheduling rule. [Read the worked review](examples/reviewer.md).

## Ask for the result you need

| Request | What you get |
|---|---|
| `Give me the A02 template.` | A copyable prompt with its input fields intact. |
| `Use A02 on these two sentences and the attached abstract.` | A verdict for each claim, including missing citations. The response identifies which passages were available. |
| `Shorten this abstract by 20%. Return only the revised paragraph.` | A shorter abstract with its conditions, numbers and uncertainty preserved. |
| `Did our revision address reviewer 2’s concern?` | A comparison against the current manuscript, including any discrepancy with the response letter. |

For one question, the skill selects a single prompt and consults additional guides only when needed. For a full review, it traces claims from the abstract to their evidence and groups findings by consequence. Review requests leave files unchanged.

## Install and run

1. [Download the skill ZIP](https://xyirabbitcc.github.io/sci-paper-skills/downloads/sci-paper-skills.zip) and extract it.
2. Place the entire `sci-paper-skills` folder in `~/.agents/skills/` for personal use or in your project's `.agents/skills/`. Keep the supporting files alongside `SKILL.md`. The entry point should be `sci-paper-skills/SKILL.md` inside the skills directory. Check for local changes before replacing an existing copy.
3. In Codex, type `$sci-paper-skills` and describe the task. Try “Run A02 on the introduction” or “Give me the A02 template.” If the skill does not appear, restart your client. See the [Codex skills guide](https://developers.openai.com/codex/skills/).

**Use prompts without installing anything.** Open the [online library](https://xyirabbitcc.github.io/sci-paper-skills/), search by keyword or ID and select **Copy prompt**. Replace the text in square brackets with your materials. For offline access, extract the [source repository](https://github.com/xyirabbitcc/sci-paper-skills/archive/refs/heads/main.zip) and open `index.html`.

## Start with one question

| Question | Prompt |
|---|---|
| Does prior work already establish my main result? | [R03 Check novelty](https://xyirabbitcc.github.io/sci-paper-skills/#R03) |
| Does the cited source support this sentence? | [A02 Verify citations](https://xyirabbitcc.github.io/sci-paper-skills/#A02) |
| Does the abstract claim more than the evidence supports? | [A03 Compare claims across sections](https://xyirabbitcc.github.io/sci-paper-skills/#A03) |
| Can a counterexample satisfy every assumption? | [R06 Test a theorem](https://xyirabbitcc.github.io/sci-paper-skills/#R06) |
| Can I shorten the abstract while preserving assumptions and numbers? | [W01 Edit the abstract](https://xyirabbitcc.github.io/sci-paper-skills/#W01) |
| Are the equations, figures and cross-references ready to submit? | [S02 Review LaTeX and layout](https://xyirabbitcc.github.io/sci-paper-skills/#S02) |

### Suggested workflows

- **[Research design · R01–R08](prompts/01-research.md)** — Define the question with R01, compare the closest prior work with R03 and design a test that distinguishes competing explanations with R07. [See a study design example](examples/study.md).
- **[Peer review · A01–A08](prompts/02-review.md)** — Run A01 on a full draft, check citations with A02 and trace claims to evidence with A03. For theory and control papers, use R05, R06, A04, A07 and A08 to check derivations, counterexamples, information timing, numerical certificates and the deployed control law.
- **[Academic writing · W01–W08](prompts/03-writing.md)** — Refine the motivation with W02 and state contributions with W03. Use W04 for proofs and W07 for figures and tables. [Read the presentation guide](skills/sci-preflight/references/presentation.md).
- **[Submission checks · S01–S08](prompts/04-submission.md)** — Check the target journal and article type with S01. Use S02–S05 for layout, numbers, reproducibility and anonymity. Draft a cover letter with S06, authorize specific edits with S07 and run S08 in a fresh context to check the revision.

## How a prompt works

Each prompt contains eight fields. The following example uses [R06](https://xyirabbitcc.github.io/sci-paper-skills/#R06). Supply the material marked `Required` and add any relevant `Optional` details. If the evidence is already in a file, identify its location.

| Field | How R06 uses it |
|---|---|
| Role | Assign an independent reviewer to test a mathematical claim. |
| Context | A flawed proof can still have a true conclusion. |
| Task | Find a small counterexample that satisfies every assumption. |
| Input | Provide the claim, domain and assumptions. Optionally identify a suspect proof step. |
| Constraints | Preserve all assumptions and the order of quantifiers. |
| Execution Protocol | Negate the conclusion, construct a candidate and substitute it into each condition. |
| Output Format | Report the candidate, assumption checks and the exact point of failure. |
| Quality Check | Leave the question open when a search finds no counterexample and no proof. |

```text
Use $sci-paper-skills to run R06. Evaluate the following claim. If a sequence of continuous functions on [0,1] converges pointwise to a continuous function, then convergence is uniform. Check every assumption of your counterexample.
```

A useful answer constructs continuous triangular peaks of height 1 on [0, 1/n], with the peak at 1/(2n) and zero values at both endpoints and outside the interval. Each fixed point eventually has value zero, yet the maximum stays at 1. The familiar sequence xⁿ fails the continuity requirement for the limit.

## Install from source

If you already installed the standalone ZIP, skip this step. From the root of the extracted repository, run the following with Python 3.9 or later.

```sh
python3 tools/install.py --dry-run
python3 tools/install.py
```

The installer places one skill in `~/.agents/skills/`. Pass `--dest` to choose a different parent directory. It stops if a folder with the same name exists.

The original [research](skills/sci-research/SKILL.md) and [preflight](skills/sci-preflight/SKILL.md) modules remain available separately. Pass `sci-research`, `sci-preflight` or `all` to the installer for one or both modules. They use `$CODEX_HOME/skills` or `~/.codex/skills`. The research module can produce an evidence map for the preflight module. Each can also work independently.

## Retrieve one prompt offline

From the extracted skill directory or the source repository, run either command with Python 3.9 or later. The first lists all tasks. The second prints the complete W01 template to standard output. It reads only the writing library and makes no network requests.

```sh
python3 scripts/prompt.py --list
python3 scripts/prompt.py W01
```

The [web library](https://xyirabbitcc.github.io/sci-paper-skills/) and the [command-line lookup](scripts/prompt.py) use the same Markdown files. You can also read them directly without Python.

## Check a LaTeX project

```sh
python3 skills/sci-preflight/scripts/tex_audit.py /path/to/main.tex --json
```

The checker follows literal source dependencies and reports duplicate labels, unresolved references, missing graphics and bibliography issues with file paths and line numbers. The main file's parent is the default project root. Override it with `--root`. Check separately compiled supplements individually.

Exit code 0 means no findings within scope, 1 means issues or items requiring review, and 2 means an invalid entry point or arguments. The script runs offline without executing TeX. Dynamic paths, conditional compilation and cross-document references may need manual review. Compilation, visual inspection, citation verification and mathematical review are separate checks.

## Maintain and contribute

After editing the prompts, instructions, guides or checker, rebuild the reader and standalone ZIP, then run the tests.

```sh
python3 tools/build_reader.py index.html
python3 tools/install.py --pack
python3 -B -m unittest discover -s tests -v
```

### Check the answers as well as the files

The [ten evaluation cases](evals/evals.json) use fictional inputs. Give only the `prompt` field to a fresh session with the installed skill. Compare the response with `expected_output` and each assertion afterward. When comparing versions, use the same model, inputs and tools in separate sessions. Record any missed check, unnecessary action or unsupported claim. The offline unit tests check the package and its tools. They do not grade model responses.

Full-text verification, compilation and remote editing require the corresponding tools and access. Check current journal rules for the specific article type. The worked examples are fictional. For issues and contributions, use synthetic data or public material you have permission to share. Include the expected result, observed result and a reproducible example. Keep unpublished manuscripts, private reviews, collaboration links and credentials out of public submissions.
