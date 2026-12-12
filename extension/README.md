# Decision science extension — synthetic onboarding case

This extension preserves the original experiment. It is an AI-assisted portfolio exercise, not a live company experiment. Run from the repository root:

```bash
python experiment.py
python extension/decision_analysis.py
```

## Executive decision
Observed completion: 413/2,000 vs 463/2,000. Absolute lift +2.50 percentage points; relative lift +12.11%. Two-sided p=0.05593; approximate 95% CI −0.06 to +5.06 percentage points. Do not claim a confirmed improvement or recommend an unconditional rollout. A fresh, preplanned experiment is appropriate if the expected value justifies it.

## Review checklist
- Verify one record per assigned eligible user, binary endpoint, complete outcomes and intended allocation. The sample-ratio mismatch (SRM) chi-square check is demonstrated; equal group sizes are imposed by the simulation, not evidence that live assignment works.
- For a live experiment: persist random assignment at user level; analyze intention-to-treat; predefine a seven-day completion window (proposed, not measured here); investigate missingness, duplicate events, cross-device assignment and concurrent launches.
- Primary metric: completion per assigned user. Proposed guardrails: seven-day retention, error rate and support requests; thresholds must be agreed before launch. None are measured in the original dataset.
- Set alpha, power, minimum meaningful effect and stopping rule before observing results. The script computes fresh sample sizes for several effect sizes; do not extend the original fixed-horizon test until significant.
- A null Monte Carlo simulation compares one final look, naive daily-style repeated looks, and ten Bonferroni-adjusted looks. This is a conservative multiple-look illustration, not an optimized group-sequential design. Actual group sequential boundaries can use a prespecified alpha-spending plan.
- Subgroup analyses (device, geography, acquisition channel) are not supported by the current dataset. In a live study use prespecified interaction tests, multiple-testing control and uncertainty intervals.
- For a nonrandom rollout consider difference-in-differences with a credible comparison group and parallel-trends assessment; do not present observational associations as randomized effects.

## Decision economics (assumptions, not measured)
At 100,000 eligible users, $10 incremental contribution per additional completion and $15,000 one-time rollout cost, break-even absolute lift is 1.5 percentage points. Calculate net value at the estimated lift and both confidence bounds; these are effect-based scenarios, not a prediction interval for profit. Validate contribution and costs with business owners. The observed point estimate alone does not establish positive net value.

## Recommendation for a fresh test
Choose a minimum meaningful effect independently of the observed result, based on business economics and risk; for example 2 percentage points if stakeholders agree. Estimate sample size with the code, prespecify guardrails, and test at the agreed horizon or valid sequential boundaries. Use a staged rollout only if risk controls, evidence and decision criteria support it. Monitor after deployment.

## Scope
No production deployment, real customer outcomes, observed retention, or causal business impact is claimed. The extension adds analysis and a review plan; it does not pretend the unmeasured checks were performed on real data.
