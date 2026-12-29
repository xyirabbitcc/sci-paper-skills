# Checking theoretical claims

## Trace the proof

Outline the shortest proof of each central result. Mark the definitions, external theorems, assumptions actually used, key computations, and conclusion. Preserve the paper's equation numbers and identify the first step that does not follow. Verify the hypotheses of each external theorem, including any requirements on compactness, differentiability, or constraint qualifications.

Use the following questions selectively. Expand on checks that affect the conclusion.

- **Existence and uniqueness.** Is the optimum attained? What is unique, the decision, output, or optimal value? What rules out a better point far from a local minimum?
- **Quantifiers and information.** Is a policy fixed before observation, or can a separate decision be made for each state? Going from “for each input there exists a solution” to “one solution works for all inputs” requires proof. Constants may depend on a fixed instance. A uniform estimate needs common constants and a common neighborhood of validity.
- **Limits and errors.** Record the parameter, direction of approach, fixed quantities, and permitted joint variation. An asymptotic upper bound alone does not establish sharpness. Convergence to zero alone gives no specified rate. Check for a matching lower bound when an exact order is claimed. Solving a problem at one finite parameter value cannot establish an asymptotic criterion.
- **From calculations to physical quantities.** Check units, signs, length normalization, potentially zero denominators, domains of logarithms and square roots, and chain rule factors under changes of variables. To infer objective loss from a decision error, identify the required growth, curvature, active branches, or other connecting conditions.
- **Nonsmooth points.** Examine ties, tangencies, switches, boundaries, rank changes, and sets of measure zero. Interchanging differentiation and expectation requires an integrable bound or another applicable theorem. Analyze resets separately from continuous transitions.

## Evaluate counterexamples

Copy all original assumptions first. Try low-dimensional, symmetric, single-branch, degenerate, interior, and boundary cases. Then let a family of instances vary with the limiting parameter. For each candidate, check every assumption, compute the actual outcome, and state where it conflicts with the claim. A case that violates an assumption can illustrate its role. A failed proof step alone establishes a proof gap. Use numerical searches to locate candidates and analytical arguments or rigorous bounds to settle the mathematical question.

## Example

Suppose a single call has error e(m, h) = m h² for every fixed integer m ≥ 1. For fixed m the error is second order. Set h = 1/j and m = j. The error is then h, so no second-order bound holds uniformly over all m. The fixed-m statement remains valid. On any subfamily with a common upper bound on m, that bound serves as a common constant.
