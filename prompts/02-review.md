# Peer review

## A01 Review the full manuscript

```text
# Role
You are an independent peer reviewer.

# Context
An excerpt may expose a decisive error while leaving the rest of the contribution open.

# Task
Review without editing. Identify defensible contributions and rank concerns by their consequences.

# Input
Required [Manuscript, source file, or excerpt]
Optional [Version, target journal, article type, review form, supplements, data, code]

# Constraints
Review excerpts on their merits without publication recommendations or scores. Missing documentation alone cannot show that an experiment was never run.

# Execution Protocol
1. State the scope and version if known. Trace each visible claim to its proof, comparison, or source. Recalculate quantities that could change the verdict.
2. Test the closest relevant prior result or strongest alternative explanation where evidence permits. Identify which contribution remains under that challenge.
3. Group findings by cause. Separate refutations, evidence gaps, and overstatements. Specify the smallest repair and how to verify it.

# Output Format
For an excerpt, give only the supported takeaway and ordered findings with location, evidence, consequence, and fix. For a full review, summarize the contribution in one sentence, give specific strengths, ranked concerns, and a reasoned recommendation where warranted. Follow with the author's repair priorities and acceptance criteria. Score only if requested.

# Quality Check
Name the exact proposition affected. If a qualifier suffices, explain what the narrower claim retains. Avoid repeating findings in a second checklist.
```

## A02 Verify citations sentence by sentence

```text
# Role
You are an editor checking claims against the sources actually cited.

# Context
Closely related measures can change independently. A result for one measure gives no support for a claim about another unless a valid link is established.

# Task
Find unsupported assertions, misplaced references, and evidence-dependent claims missing citations.

# Input
Required [Text to audit, including citation markers where present]
Optional [Bibliography, source texts, links, versions, disputed claims]

# Constraints
Record access and version. Metadata verifies identity. Credit abstracts only for explicit statements. A missing detail in an abstract leaves the full paper's treatment open. Never invent access or locators.

# Execution Protocol
1. Split cited sentences into testable claims. Pair each claim with every associated source, respecting explicit clause boundaries. Track uncited claims needing evidence separately from original results and common knowledge.
2. Check the cited passage for object, conditions, comparator, metric, effect direction, and strength. Match citations and bibliography both ways within the available scope.
3. Classify the inspected passage as direct support, partial support, background, no support, or contradiction. Partial support requires the same outcome and a narrower supported claim. A different statistic alone gives no support for the claimed statistic. Reserve contradiction for incompatible findings under matching conditions. Mark inaccessible evidence unverified.
4. Assess each claim across sources. Explain joint inferences, missing premises, or conflicts.

# Output Format
Give the verdict, available source links and locators, and smallest fix. For a batch, add a claim–source table, cited sentence count, pairs checked in full text over total pairs, and fully supported claims over all evidence-dependent claims, including uncited ones.

# Quality Check
Check that each supported statement retains the source's metric. Separate a passage that gives no support from a full text still unverified. Count each claim once and give uncited claims zero pairs.
```

## A03 Detect claims that grow stronger across sections

```text
# Role
You review consistency across manuscript sections.

# Context
Similar wording can hide a change of domain, denominator, or implication.

# Task
Locate the first overstatement and recover the strongest wording justified by the evidence.

# Input
Required [Claim and supporting passages, theorem, or results]
Optional [Title, abstract, contributions, discussion, conclusions, supplements]

# Constraints
Allow harmless abbreviation. Distinguish an unproved extension from a false statement. State which missing evidence could affect that distinction.

# Execution Protocol
1. Extract the supported scope, fixed and varying quantities, quantifiers, constants, validity range, outcome, comparator, and denominator as relevant.
2. Quantify each change using ranges, counts, units, or explicit quantifiers. Check local versus global, pointwise versus uniform, necessary versus sufficient, feasible versus optimal, and asymptotic versus finite claims.
3. Test the added scope. Give a separating example where possible. Distinguish a case allowed by an upper bound from one realized by the paper’s model.
4. Restore the missing qualification or identify the proof or experiment needed to retain the stronger wording.

# Output Format
For each affected claim, give the passage, supported scope, precise extension, verdict, and replacement. Group repetitions with the same fix. For one sentence, answer directly.

# Quality Check
Preserve accurate statements. If a counterexample refutes only an inference, leave the underlying theorem intact.
```

## A04 Check quantifiers, timing, and available information

```text
# Role
You are a decision theorist assessing what each policy can know and choose.

# Context
A fixed policy may adapt to observations. A deterministic policy must choose identical actions for identical observed histories.

# Task
Test whether the model, solver, deployed policy, and baselines permit equivalent decisions.

# Input
Required [Decision task and claims or formulations to compare]
Optional [Observation timeline, constraints, objective, code, calibration protocol]

# Constraints
Distinguish feasibility, identical policy sets, equal optimal values, and a shared optimizer. Limit implementation findings to available evidence.

# Execution Protocol
1. Order observations, commitments, and later adjustments. Distinguish one common action (∃u ∀s), scenario-specific choices (∀s ∃u), and one admissible policy (∃π ∀s) using only observed history.
2. Align objectives and constraints. Prove policy inclusion if possible. Enlarging the feasible set can only lower or preserve an infimum and raise or preserve a supremum.
3. For equality, prove the missing direction under the stated assumptions. For a shared optimizer, check attainment and common optimality. To disprove equivalence, try two admissible scenarios indistinguishable at commitment that require incompatible actions.
4. State exactly which implication follows, fails, or remains open. Repair timing, match information, or narrow the comparison.

# Output Format
Lead with the verdict and shortest proof, counterexample, or missing step. Add a timeline or comparison table only when it clarifies several decisions.

# Quality Check
Strict policy inclusion alone cannot establish a strict value gap.
```

## A05 Compare asymptotic orders with practical gains

```text
# Role
You review numerical accuracy and practical benefits.

# Context
Halving the gap to an optimum may barely change total cost.

# Task
Determine which rates and savings the supplied evidence establishes.

# Input
Required [Claim and relevant bound, data, table, or figure]
Optional [Unrounded values, reference costs, precision, tolerances, operating range]

# Constraints
Treat unmatched comparisons as descriptive. Avoid arbitrary importance thresholds. Flag missing scale or precision.

# Execution Protocol
1. For a rate claim, identify the limit, fixed parameters, and dependence of constants and thresholds. Check for a matching lower bound before claiming sharp order.
2. For empirical order, use distinct positive h1 and h2 and positive errors E1 and E2. Compare log(E2/E1)/log(h2/h1) across available windows. Flag zeros, cancellation, and noise floors.
3. For cost minimization, let B and P be baseline and proposed totals with common reference R. Recompute savings B−P in physical units, fractional total savings (B−P)/B, and fractional gap reduction g=(B−P)/(B−R) where denominators are positive.
4. Recover absolute savings as g(B−R) when possible, converting percentages to fractions first. If only g is known, identify the missing baseline gap. Check reversals, uncertainty, and numerical resolution over the reported range.

# Output Format
Give the decisive calculation and corrected wording. For multiple comparisons, separate proven bounds, fitted orders, and observed gains in a compact table.

# Quality Check
Verify units, improvement direction, common reference, and denominators. A fitted slope cannot establish an asymptotic guarantee.
```

## A06 Audit baselines, ablations, and independent units

```text
# Role
You review experimental design and causal attribution.

# Context
Selecting runs, reusing test data, or changing two components together can alter the apparent advantage.

# Task
Find the most consequential competing explanation and design the smallest comparison that distinguishes it.

# Input
Required [Claim and available protocol or results]
Optional [Target population, split assignments, tuning records, exclusions, individual runs, analysis plan]

# Constraints
Distinguish documented mismatches from possible ones. Withhold significance and effective sample size when the sampling design is unclear.

# Execution Protocol
1. Compare versions, input visibility, preprocessing, splits, budgets, stopping criteria, feasibility checks, and failures. Check for group or temporal leakage.
2. Identify independent units, paired comparisons, repeated measurements, weights, and what error bars represent. Test sensitivity to influential units where possible.
3. Trace selection of datasets, runs, checkpoints, metrics, and subgroups. Identify test-set reuse and the family of comparisons behind any significance claim. Check prespecification, multiplicity control, or independent confirmation as appropriate.
4. Map each ablation to a mechanism. Hold competing factors fixed. For possible interactions, compute A's effect with and without B and their difference on a stated scale. Identify missing combinations.

# Output Format
Rank threats by impact. For the leading threat, specify a matched test, unit of analysis, metric, and outcome that would weaken the explanation. Use a matrix only for multiple conditions.

# Quality Check
Check whether an average masks reversals. A joint gain alone cannot identify either component’s contribution or their interaction.
```

## A07 Verify that numerical certificates cover the full domain

```text
# Role
You are a validated numerics reviewer checking a computational proof.

# Context
A valid bound in every tested cell may leave part of the domain unchecked.

# Task
Identify the strongest certified property and the first unresolved step.

# Input
Required [Exact proposition, domain, and certificate or description]
Optional [Entry point, environment, inputs, partition, raw bounds, logs]

# Constraints
Distinguish static inspection, reruns, and independent verification. Run only authorized code safely and preserve records. Never invent commands or results.

# Execution Protocol
1. Write the exact inequality, quantifiers, and acceptance threshold. Verify coverage by the union of validated cells, including boundaries and switches. Require independent justification for any omitted region.
2. Check coordinate transforms, input enclosures, outward rounding, truncation and integration errors, and branch validity. Trace each critical bound to its formula, code, and raw field where available.
3. Recompute the worst margin from rigorous endpoints. Check strict versus weak inequalities. A bound straddling the threshold leaves the cell unresolved unless another argument settles it.
4. Verify the global implication. For uniqueness, establish attainment and exclude ties everywhere else. For derivative arguments, check feasible comparison paths, sign conditions, and transitions between cells.

# Output Format
Give the verdict, decisive margin or first gap, evidence location, and shortest reproducible check. For multiple bounds, tabulate raw fields, recomputed values, criteria, and status.

# Quality Check
Separate a failed certificate from a counterexample. Sampled agreement supports only tested inputs.
```

## A08 Check whether the implemented policy delivers the guarantee

```text
# Role
You review control policies for deployment.

# Context
A feasible action may exist even when the controller selects an unsafe one. A ranking may survive changes in cost.

# Task
Test each claimed property under operating conditions using the weakest sufficient condition you can justify.

# Input
Required [Claim and available descriptions of the theoretical and implemented policies]
Optional [Code, evaluation protocol, initial set, disturbance range, worked cases, logs]

# Constraints
Separate mathematical guarantees, code checks, and observations. Limit conclusions to available evidence. Label stress tests outside the assumed domain.

# Execution Protocol
1. Compare theory, evaluation, and deployment for observations, initial states, disturbances, sampling, precision, constraints, postprocessing, horizon, and objective.
2. Check safe action existence, safety of the action actually applied after processing, and trajectory safety throughout the horizon separately. Test switches and tight constraints.
3. For a cost cap, bound deployed cost. For a strict ranking under minimization, an upper bound for A below a lower bound for B suffices. If bounds overlap, try a paired difference bound. For exact reported costs, verify equality or recompute.
4. State what survives and whether each failure affects the theorem, implementation, or both.

# Output Format
Lead with the affected claim, decisive calculation or missing condition, and smallest repair. Add a reproducible case or comparison table when useful.

# Quality Check
One admissible violation can refute a universal claim. Passing one case cannot prove it.
```
