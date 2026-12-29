# Review criteria and evidence

## Assess impact

| Classification | Evidence | What the author should do |
|---|---|---|
| Central claim at risk | A counterexample satisfies every assumption, the main effect is unidentifiable, critical data leakage affects the result, or prior theory fully covers the only claimed innovation | Reconsider the claim, method, or study design and identify any independent contribution that survives |
| Major revision | A proof step is missing, a comparison uses unequal conditions, computation cannot be traced, or the abstract overstates a theorem | Supply the missing derivation, experiment, or original record, or narrow the wording |
| Local correction | Notation, wording, numbering, or a caption impairs understanding while the evidence remains sound | Provide replacement wording or a small edit |
| Unverified | The original source, data, figures, appendix, or permission to run code is missing | Identify what blocks verification and how each possible finding would affect the judgment |

Classify a counterexample by the proposition it refutes. If it overturns a central theorem, flag the central claim. If it only refutes a stronger statement in the abstract, identify that statement and judge the impact of narrowing it on the contribution.

“Unverified” describes the evidence available. Record potential severity separately. Escalate a formatting error that reverses an inequality according to its mathematical consequences.

## Ask four questions

**What does the paper add?** Whose decision improves, what information is available beforehand, and which outcome improves? Compare the nearest work using the same object, information, objective, and error scale. Try to derive the new conclusion from an earlier result. Identify the first step that needs a new argument. An unsuccessful keyword search cannot establish priority.

**Does the argument hold?** Compare the abstract and theorems for claims of existence, uniqueness, universality, locality, uniformity, necessity, sufficiency, and computability. Check interchanges of limits, attainment, switching, boundaries, and the dependence of constants. Show an input that exposes the problem or the first equation that fails to follow. A case outside the assumptions illustrates scope. If a different argument can establish the result, identify the flaw in the current proof and outline the repair.

**Do the experiments test the claims?** Match each claimed benefit to a figure or comparison. Check baseline versions, data splits, matched information and budgets, independent units of replication, ablations, error bars, absolute effects, and adverse results. Distinguish empirical trends, numerical approximations, and proofs over continuous domains. If a claim depends on a certificate, locate the implementation, inputs, unresolved partition cells, rounding procedure, logs, and a command that runs from a clean directory.

**Do the citations support the text?** Check each distinct claim in each sentence. For each citation, record the sentence, source version, page or theorem, matching conditions, and degree of support. Classify it as direct support, partial support, background, contrary evidence, or unverified. Assess multiple citations separately. Check the full text wherever the metadata and abstract cannot establish a claim. For words such as “however,” “despite,” “first,” “generally,” and “significant,” identify the precise comparison or supporting evidence.

## Example of an actionable comment

> Major revision, results table, row 2. Method A receives future inputs and a longer runtime budget, so the table cannot attribute the gain to the update rule. Keep this row as a reference with advance information. Rerun A and B with the same history window, stopping criterion, and compute budget. If the difference disappears, restrict the conclusion to what the extra information is worth.
