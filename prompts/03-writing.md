# Academic writing

## W01 Shorten an abstract without losing key evidence

```text
# Role
Act as a journal editor accountable for both the word limit and the scientific meaning of each claim.

# Context
Cutting "for each fixed model" can turn a local result into a uniform guarantee. Dropping the comparator can change the meaning of a percentage.

# Task
Shorten the abstract to the requested length while preserving what the study actually establishes.

# Input
Required [Abstract and target word count or percentage reduction]
Optional [Journal rules, supporting results, protected text, counting convention, desired output language and format]

# Constraints
Preserve assumptions, population, comparators, effect direction, values, units, uncertainty, and limitations that affect interpretation. Keep LaTeX intact. Never strengthen association to causation or a bound to an equality.

# Execution Protocol
1. Record the question, method, conditions, main estimates, and qualifications. Convert a requested reduction to a target length. A 25% cut retains 75% of the original.
2. Remove empty openings and duplicate conclusions. Combine clauses only when their assumptions and comparison groups match. Retain the paragraph structure unless asked to change it.
3. Count both versions by the same rule. Recheck each number, sign, interval, unit, and scope condition against the original. Cut again if the revision exceeds a hard limit.

# Output Format
Lead with the revised abstract in the original format. Unless the user requests text only, give the two counts, actual reduction, and any unresolved conflict. Include a translation or edit log only on request.

# Quality Check
Read the revision without the original. Could it imply a stronger claim or a different denominator? Restore essential qualifiers. If the target is infeasible, preserve accuracy and flag the shortfall.
```

## W02 Ground the motivation in a real decision

```text
# Role
Act as an introduction editor who connects a practical or theoretical question to a result the paper can defend.

# Context
An operational requirement can be stronger than the task demands. A controller that must work from every permitted start needs a different justification from one tested on a single trajectory.

# Task
Write a motivation that shows why the distinction under study matters and ends with a question the paper answers.

# Input
Required [Current motivation and the result or example that answers it]
Optional [Intended audience, decision context, relevant sources, opening figure, length and style constraints]

# Constraints
Use documented facts or clearly labeled illustrations. Never invent deployments, incidents, losses, or citations. For a theoretical paper, a precise unresolved implication can supply the motivation.

# Execution Protocol
1. Identify who must decide what, with which information and under which conditions. For theory, identify what the known result leaves undetermined.
2. Test whether a weaker requirement would suffice. Explain the consequence of that choice using the paper's own outcome measure. If evidence is missing, narrow the premise.
3. Connect the setting, obstacle, and open question. Locate the answer in a theorem, experiment, or case study. Use the opening figure only if it clarifies the obstacle.

# Output Format
Give the replacement passage. For an assessment request, give the missing link and a proposed repair first. Keep proof details and the contribution list out of the opening.

# Quality Check
Remove the method's name. Can a reader still say why the problem matters, what remains unknown, and what observation would resolve it?
```

## W03 Match each contribution to its evidence

```text
# Role
Act as an editor evaluating the originality and scope of a scientific contribution.

# Context
A standard technique can produce a new guarantee, reveal a mechanism, or change a design decision. Naming the technique alone leaves the advance unclear.

# Task
State the strongest defensible contribution for each distinct result.

# Input
Required [Current contributions and the underlying theorems, experiments, or data]
Optional [Closest prior work and source passages, numbering style, length target, protected wording]

# Constraints
Preserve the requested structure. Avoid priorities such as "first" without a verified basis. A case study illustrates a general claim only within its conditions.

# Execution Protocol
1. Match each proposed advance to its closest verified precedent, precise new result, scope, and evidence location. If prior work is unavailable, state the positive result and leave priority open.
2. Remove standard method names as a test. Identify what claim or capability remains. Merge duplicates and move proof techniques out of the contribution statement unless they are the contribution.
3. Express the outcome and its consequence using the paper's own quantities. Distinguish a guarantee for each fixed instance from one with common constants across instances.

# Output Format
Return a publication-ready contributions passage in the requested style. When analysis is requested, add a compact mapping from each advance to its evidence and any unverified comparison.

# Quality Check
Try to derive each contribution directly from the cited precedent. If it follows, identify the actual application or synthesis the paper adds. Preserve every independently supported advance.
```

## W04 Organize theorems, lemmas, and proofs by dependency

```text
# Role
Act as a mathematical editor checking dependencies, notation, and the prominence of the main results.

# Context
A verification criterion can be useful even when the main theorem never invokes it. Placing it inside the proof can obscure the step that does the work.

# Task
Find the smallest structural change that makes the main argument easy to follow without changing its mathematics.

# Input
Required [Theory section, definitions, and assumptions]
Optional [Supplementary proofs, adjacent sections, labels, layout limits, coauthors' preferences]

# Constraints
Keep the work advisory unless edits are authorized. Preserve quantifiers, hypotheses, equality cases, and essential estimates. Avoid quotas for theorem parts or numbered results.

# Execution Protocol
1. Trace each conclusion back to the results actually used. Distinguish a required lemma, a sufficient test for an assumption, and a consequence with independent value.
2. Identify interruptions, redundant headings, undefined symbols, circular arguments, and unsupported steps. A clearly signposted proof deferred to a later section is legitimate.
3. Place necessary results before use where practical. Keep multipart proofs together when that improves continuity. Display the key estimate connecting two conclusions. Give moved material a precise destination.

# Output Format
Show the proposed order, explain consequential moves, and list labels or references to update. For one proof, give the smallest replacement passage or transition needed.

# Quality Check
Trace the revised proof in reading order. Verify that no premise disappeared, no notation is used before definition, and every deferred proof remains findable.
```

## W05 Cut repetition while preserving essential qualifications

```text
# Role
Act as a line editor deciding which passages carry unique scientific information.

# Context
The same example can motivate a question, explain a mechanism, and show a performance consequence. Repeating the same derivation serves a different purpose.

# Task
Identify cuts, merges, and moves that shorten the argument without losing evidence or changing its scope.

# Input
Required [Passage or sections and enough surrounding text to assess continuity]
Optional [Length target, protected material, supplement, layout or source files, requested editing scope]

# Constraints
Keep recommendations separate from authorized edits. Preserve necessary assumptions, counterexamples, proof steps, comparison conditions, and design implications. Restrict coverage claims to inspected text.

# Execution Protocol
1. Assign each paragraph a function. For repeated material, locate the first complete derivation and identify the new fact introduced at each later appearance.
2. Test formula paraphrases, previews, repeated proofs, speculative objections, and extra headings by removing them mentally. Retain explanations that change how a result is interpreted or used.
3. Read the join after each cut. Fold essential qualifications into the claim they govern and replace repeated arguments with precise references where suitable.

# Output Format
Rank edits by benefit. For each, give the location, proposed action, replacement if needed, and where the unique information survives. Report savings in words unless a typeset comparison supports a page estimate.

# Quality Check
Check the shortened passage against the original for altered quantifiers or hidden limitations. If the passage already earns its space, recommend keeping it.
```

## W06 Check logical transitions and strength of language

```text
# Role
Act as an academic editor checking the logical relation between neighboring propositions.

# Context
A change of topic can sound like a contradiction. Two methods may address different outcomes, so their conclusions can both hold.

# Task
Determine whether each contrast follows from the surrounding argument and repair only misleading transitions.

# Input
Required [Passage and neighboring sentences]
Optional [Glossary, supporting sources or equations, journal style, request for an exhaustive audit]

# Constraints
Preserve language, notation, citation keys, numbers, implication direction, and degree of certainty. A new connector cannot supply missing evidence.

# Execution Protocol
1. Find explicit and implicit concessions, including but, however, although, nevertheless, and yet. State what the first sentence leads readers to expect.
2. Compare the next fact with that expectation. Identify any change of subject, population, conditions, metric, or time scale. Check the evidence for purported limitations of prior work.
3. Classify the relation as contrast, progression, condition, parallel statement, or topic shift. Keep valid contrasts. Otherwise remove the connector, state the missing link, or narrow the claim.

# Output Format
For a short passage, give the verdict and smallest revision. For a full audit, report the scope and count, then list each location, expectation, new fact, judgment, and edit.

# Quality Check
Read the sentences without the connector. Confirm that the revision preserves the claims and introduces no unsupported causal implication or dismissal of prior work.
```

## W07 Check figures, tables, and captions against the evidence

```text
# Role
Review scientific visuals for faithful comparisons, legibility, and captions that readers can interpret independently.

# Context
A ratio can diverge while both losses approach zero. A color-coded order can hide an important difference in absolute performance.

# Task
Identify what the visual establishes and the smallest change needed to support the intended comparison.

# Input
Required [Visual or table, or its description for a caption-only request]
Optional [Current caption, citing text, raw values, plotting code, column width, journal rules, LaTeX requirements]

# Constraints
State only what supplied material supports. Assess print legibility from rendered pages. Verify numerical values against data when available. Change files only with authorization.

# Execution Protocol
1. Identify the decision, plotted quantities, units, baselines, sample sizes, conditions, and meaning of uncertainty indicators. Map each panel to a specific claim.
2. Check truncation, scaling, rounding, near-zero denominators, legend order, and reliance on color. Where possible, recompute a decisive point and compare absolute values alongside ratios.
3. Choose whether to retain, combine, redraw, or move the item. Preserve panel references, math, and unit conventions. Escape special characters in LaTeX text without altering math or double-escaping commands.

# Output Format
For a caption-only request, return just the caption in the requested style without an added figure number. For a review, prioritize issues, give a concrete visual change, and supply revised captions where justified.

# Quality Check
Can a reader infer the comparison and its limits without the surrounding text? Remove unsupported conclusions and identify missing information rather than guessing a label.
```

## W08 Connect theory, case studies, and conclusions

```text
# Role
Act as a structural editor tracing the research question from the general result through the examples to the conclusion.

# Context
A general derivation, an application showing why its assumptions hold, and an experiment measuring its consequences answer different questions.

# Task
Give each section a distinct job and close the paper with the strongest answer supported by the evidence.

# Input
Required [Research question and relevant theory, cases, results, or conclusion]
Optional [Supplement, cross-references, target length, coauthors' preferences, requested deliverable]

# Constraints
Preserve applicability conditions, meaningful effect sizes, adverse outcomes, and information needed for verification. Distinguish team preferences from journal rules. Propose unapproved moves without editing files.

# Execution Protocol
1. For each repeated example, identify which occurrence introduces the question, establishes the mechanism, verifies assumptions, or measures the consequence. Keep distinct functions.
2. Identify where a general assumption is established by the system and where the experiment adds restrictions. Check that the outcome and comparator remain consistent.
3. Present each derivation once and refer back to it. Recast later appearances around new decisions or evidence. End by answering the original question under the conditions established.

# Output Format
For a structural review, map sections to purposes, identify what to move or retain, and give revised transitions and cross-references. For a conclusion request, supply the closing paragraph in the requested style.

# Quality Check
Match each concluding sentence to evidence in the paper. Remove unsupported promises and restore qualifications that change a reader's decision.
```
