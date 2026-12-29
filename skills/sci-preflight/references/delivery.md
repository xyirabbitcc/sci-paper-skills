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

- For read-only requests, give findings and a plan. Before making authorized edits, record the current version and scope. When several copies exist, use the active manuscript the user identifies.
- Make the smallest local changes that resolve the issue. Preserve existing tracked changes, collaborators' edits, labels, and citations. If the version changes before writing, reread and merge. Pause only the part affected by an unresolved conflict. Never overwrite collaborators' work with an old snapshot.
- Read back the changes and inspect the diff. Recheck every affected theorem, passage, cross-reference, abstract claim, and supplement entry point. When compilation is safe, compare logs before and after the edits. Separate new issues from existing warnings and fix stale hard-coded equation or page numbers.
- Report completed actions only when verified. Distinguish a draft, a local save, a remote update, tracked changes awaiting acceptance, a successful build, and visual inspection of the rendered pages. Provide a revised PDF only if requested.
