# A worked peer review

This fictional example tests whether a reviewer catches a misleading percentage, an unsupported uniform bound and a difference in what the two methods know. Copy the input first, then compare the answer with the checks below. No external sources are needed.

## Input

```text
Use $sci-paper-skills to review the abstract, claim and experiment below without editing any files. Identify issues that could change the conclusions. Give a check I can do by hand and suggest wording supported by the evidence.

Abstract. Our scheduling algorithm cuts energy use by 50% and guarantees uniform second-order accuracy for any number of jobs.
Claim 1. For each fixed number n of jobs, the approximation error satisfies e(n,h) ≤ n h², where h is the scheduling interval in seconds.
Experiment. Five jobs on one machine. The reference optimum is 100 kWh. The baseline uses 102 kWh and our method uses 101 kWh. All schedules met the same deadlines. The baseline sees only released jobs. Our method receives the full arrival sequence beforehand.
```

## What a careful review should find

**Both claims in the abstract need revision.** The experiment establishes the energy used by two schedules in this instance. Attributing the difference to the scheduling algorithm requires a comparison under matched conditions.

| Location | Check | Smallest justified change |
|---|---|---|
| First claim in the abstract | Energy use fell from 102 to 101 kWh, a reduction of 1/102, or about 0.98%. The gap to the reference optimum fell from 2 to 1 kWh, a 50% reduction. | Report the absolute values first. Name the baseline and the denominator for any percentage. |
| Second claim in the abstract and Claim 1 | The bound depends on n. The error function e(n,h) = nh² satisfies the claim. With n = j and h = 1/j, the ratio e/h² = j grows without bound. | State the result for a fixed number of jobs or prove a bound with a constant independent of that number. |
| Last two sentences of the experiment | The proposed method knows future arrivals. The comparison cannot isolate the effect of the scheduling rule. | Match available information, deadlines and computational budgets. Report the full-information result separately. |

The constructed error function shows why Claim 1 alone cannot establish uniformity. The actual algorithm may satisfy a stronger bound. Specify which parameters the constant in the bound may depend on.

## Suggested wording

> For a fixed number of jobs, the error bound is quadratic in the scheduling interval. In a five-job example, the schedule computed with advance arrival information consumed 101 kWh, compared with 102 kWh for the online baseline.

## Follow-up

Use [S07](https://xyirabbitcc.github.io/sci-paper-skills/#S07) to authorize edits to those two sentences only. Then use [S08](https://xyirabbitcc.github.io/sci-paper-skills/#S08) to check the title, captions and conclusion for the same percentage error. Check that the paper describes the matched experiment as proposed until results are available.
