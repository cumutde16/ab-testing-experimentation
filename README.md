# Onboarding A/B Test — Statistical Experimentation

An AI-assisted, reproducible portfolio experiment using synthetic user data. No company or customer data is used. The scenario models a simplified onboarding flow; it does not establish real-world business impact.

## Design

- Control A: standard onboarding; treatment B: shorter onboarding.
- Binary completion endpoint, 2,000 simulated users per arm, seed 42.
- Assumed conversion probabilities: 20% and 24%.
- Two-sided alpha: 0.05; target power: 80%; minimum detectable absolute difference: 4 percentage points.
- Approximate planned sample size: 1,683 per arm. Fixed sample; no optional stopping.

## Results

| Group | Users | Completions | Rate |
|---|---:|---:|---:|
| A | 2000 | 413 | 20.65% |
| B | 2000 | 463 | 23.15% |

Absolute difference: +2.50 percentage points. Relative lift: +12.11%. Pooled two-proportion z-test: z=1.91158, two-sided p=0.055930. Approximate unpooled Wald 95% confidence interval: [-0.06, 5.06] percentage points.

## Decision and limitations

Do not reject the null hypothesis at alpha 0.05. The positive observed difference is inconclusive, not proof of a real treatment effect. For a live experiment, randomize eligible users, persist assignment, use intention-to-treat analysis, check sample-ratio mismatch and missing outcomes, predefine observation windows and guardrails, and verify instrumentation. Guardrails were not simulated or measured.

## Reproduce

Python 3.11+ recommended.

```bash
python -m pip install -r requirements.txt
python experiment.py
```

The script generates synthetic_users.csv and results.md. The included CSV is the fixed-seed demonstration dataset. No external API or credentials are required.
