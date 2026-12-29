# Choosing the next experiment

This fictional example tests whether a reviewer can distinguish the research question from what the current evaluation measures.

## Input

```text
Use $sci-paper-skills to assess my research direction. We collected 500 consecutive readings from each of six machines. For each machine we randomly assigned 80% of the rows to training and 20% to testing. The new model achieved 6% lower mean absolute error than the baseline. Can I claim that it improves fault prediction on unseen machines? Give advice only.
```

## Recommended decision

**Keep the research question and change the evaluation.** The random split can place adjacent observations from the same machine in training and testing. The reported comparison covers machines seen during training. If fault prediction means early warning, define the event and forecast horizon, then explain how mean absolute error on the continuous target relates to the warning decision.

**Hold out one entire machine at a time.** Fit the model, estimate preprocessing parameters and tune hyperparameters using only the other five machines. Give each method the same history available at prediction time. If conditions drift over time across machines, enforce chronological splits and separate overlapping windows. Report each machine's sample size, absolute errors and paired differences from the baseline. Because training sets overlap, the six fold scores are statistically dependent.

| Outcome | Interpretation and next step |
|---|---|
| Most machines show an improvement | Report transfer performance and its variation across those machines. State the population to which the result might generalize. |
| One machine accounts for most of the improvement | Examine its measurement scale, sample weight and underlying distribution. |
| Only the random split shows an improvement | Limit the claim to previously seen machines. Test whether the gain depends on adjacent observations or machine-specific features. |

## Wording supported by the current report

> Under a random within-machine split, the model reduced mean absolute error by 6% relative to the baseline.

The 6% figure comes from the supplied description. Raw predictions and labels are unavailable, so the arithmetic, fairness of the comparison and performance on held-out machines remain unverified.
