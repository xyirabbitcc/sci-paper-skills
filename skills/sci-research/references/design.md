# Study design and independent checks

## Give each claim a decisive comparison

Predict the outcome under the proposed mechanism and under the strongest competing explanation. Choose the smallest experiment that distinguishes them. A figure consistent with both can serve as a descriptive illustration. Select the table fields that fit the study.

| Claim | Comparator and strongest baseline | Held fixed | Single change | Primary metric and units | Criterion and rationale | Interpretation if the test fails |
|---|---|---|---|---|---|---|

- Match available information, training or calibration data, preprocessing, versions, tuning budgets, solver tolerances, feasibility screening, and hardware. Report an ideal solution that uses extra information separately as a reference or, where justified, an upper bound.
- Distinguish independent units, nested or repeated measurements, and stochastic reruns. Split training and test data by the units that will be unseen at deployment. Respect group boundaries throughout preprocessing, feature selection, and tuning. Check for overlapping time windows in forecasting. State the estimand and assumptions behind uncertainty estimates. Do not count time points or random seeds as independent subjects. An observed association alone cannot establish the effect of an intervention.
- Give absolute values, differences, and the denominator of any relative measure. When the denominator approaches zero, prioritize raw values and decision thresholds. Evaluate asymptotic behavior, practical gains over a finite range, and computational cost separately.
- Change one interpretable factor at a time in ablations. Test boundaries, failure cases, or external validity separately. Identify which checks were prespecified and which were prompted by the data.
- For mathematical guarantees, consider examples satisfying the assumptions, cases near their limits, and diagnostic cases outside the stated scope. Use benchmark rankings only where they answer the research question.

## Keep an audit trail

Choose a table entry or curve that could change a decision. Trace it back to the raw inputs, transformations, scripts, parameters, versions, and outputs. Inspect scripts before deciding how to run them safely. Recompute in a separate directory to protect reference results. Explain whether rounding, numerical error, or statistical variation determines the comparison tolerance. If no code ran, report only static findings and commands for a future run.

| Evidence | What it supports | What still needs checking |
|---|---|---|
| Finite spot checks | Results at the tested inputs | Bounds between points, full coverage, or proof |
| Higher precision or a finer grid | Evidence of numerical stability | Truncation error, model error, and independent implementation |
| Interval or formal verification | Bounds under verified assumptions over the verified domain | Complete partition coverage, unresolved cells, rounding, switches, and failure handling |
| Rerun from raw inputs | Whether the implementation reproduces recorded results | Independent validation of the model and method |

For deployment claims, check numerical precision throughout the process, from raw inputs through the final feasibility check. Disclose any intermediate use of higher precision, advance information, or offline computation.
