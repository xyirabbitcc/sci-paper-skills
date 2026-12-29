# Submission and revision checks

## Figures, equations, and submission files

1. Inspect the rendered PDF for column spans, font sizes, line weights, clipping, legends, grayscale legibility, equation overflow, whitespace, and float order. Trace units, denominators, error bars, significant digits, and sample sizes in each figure and table back to the original results. If only source files are available, mark visual checks as unverified.
2. Check each equation for first definitions, vector dimensions, subscripts, superscripts, signs, inequality directions, numbering, and cross-references. Compare repeated values across the abstract, main text, figures, tables, appendices, and scripts. Recompute at full precision before comparing at the displayed precision.
3. Apply the current requirements for the target journal and article type. Check the main file, supplements, cover letter, source figures, authors and affiliations, anonymization, ethics and conflict disclosures, funding, data and code statements, and generative AI disclosure where applicable. Inspect file names, metadata, repository links, comments, and revision history. Flag facts that only an author can confirm.
4. Check recipient access separately for public and anonymous materials. Look for exposed identities, unpublished data, third-party material, and absolute paths. A local file opening successfully says nothing about reviewer access. Obtain the relevant authorization before submitting, accepting all tracked changes, sending email, or making a repository public.

## Optional read-only LaTeX check

Run this command from the parent of the `references/` directory containing this guide. It requires Python 3.9 or later and uses only the standard library.

```sh
python3 scripts/tex_audit.py /path/to/paper/main.tex --json
```

The project root defaults to the main file's parent directory. If the entry point is in a subdirectory and compilation starts from the project root, add `--root /path/to/paper`. Check one entry point at a time. Run a separate check for each independently compiled appendix. Exit code 0 means the scan found no issues within its scope, 1 indicates errors or items for review, and 2 indicates invalid arguments or an unusable entry point.

The checker scans reachable UTF-8 source files, common labels, citation keys, and figure paths without running the project. Verify actual dependencies manually for conditional compilation, paths built from macros, generated files, and external labels. Explain discrepancies between static findings and compilation results. A resolved citation key establishes that an entry exists. Read the source to determine whether it supports the sentence.

## Review, edit, and verify shared work

- Keep reviews and proposed edits read-only. For an approved revision, record the active target, version, tracking state and scope. Define how to verify each requested change.
- Check the version again before writing. Reread and merge intervening edits. Pause only the part affected by an unresolved conflict. Preserve collaborators' changes, labels and citation keys. Flag any necessary fix outside the approved scope.
- Reopen the same target after saving. Compare the saved text with the baseline and check every approved item. Without a readback, report the save as unverified. Distinguish a proposed patch, a local save, a remote save and tracked changes awaiting acceptance.
- Recheck affected theorems, abstract claims, cross-references, hard-coded numbers and supplement entry points. When safe and authorized, compare build logs before and after the edits. Report build and visual checks separately. Provide a revised PDF only if requested.
- For a revision audit, test each concern against the current manuscript before consulting the response letter. Use the baseline to distinguish new defects from existing ones. If the baseline is missing, report present defects without attributing them to the revision. Limit readiness judgments to the material inspected and flag missing evidence that could change the decision.
