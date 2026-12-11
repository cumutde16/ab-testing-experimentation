"""Reproducible simulated onboarding experiment; not company or customer data."""
import numpy as np
import pandas as pd
from scipy.stats import norm
from pathlib import Path

OUT = Path(__file__).parent
rng = np.random.default_rng(42)
n = 2000
# Assumed conversion probabilities for simulation, not observed production effects.
a = rng.binomial(1, .20, n)
b = rng.binomial(1, .24, n)
df = pd.DataFrame({'user_id': np.arange(2*n), 'variant': np.repeat(['A','B'], n), 'converted': np.r_[a,b]})
assert df.user_id.is_unique and df.converted.isin([0,1]).all()
s = df.groupby('variant').converted.agg(['count','sum','mean'])
p1,p2 = s['mean']; diff = p2-p1
pooled = (a.sum()+b.sum())/(2*n)
z = diff/np.sqrt(pooled*(1-pooled)*2/n)
p = 2*norm.sf(abs(z))
se = np.sqrt(p1*(1-p1)/n+p2*(1-p2)/n)
lo,hi = diff + np.array([-1,1])*norm.ppf(.975)*se
pbar=(.20+.24)/2
required = int(np.ceil((norm.ppf(.975)*np.sqrt(2*pbar*(1-pbar))+norm.ppf(.8)*np.sqrt(.20*.80+.24*.76))**2/.04**2))
print(s.to_string())
print(f'difference={diff:.5f}; relative lift={diff/p1:.5f}; z={z:.5f}; p={p:.6f}; CI=[{lo:.5f},{hi:.5f}]; planned n/group={required}')
df.to_csv(OUT/'synthetic_users.csv',index=False)
report=f'''# Onboarding A/B test — simulated portfolio experiment

This experiment uses synthetic data, not company production data. Assumed conversion rates are 20% and 24%; results cannot establish real user behavior or causal business impact.

## Design
A: standard onboarding. B: shorter onboarding. Primary endpoint: binary completion per assigned user. Simulated independent user groups, 1:1 allocation, 2,000 users per arm, seed 42. Two-sided alpha 0.05, target power 80%, assumed baseline 20%, minimum detectable absolute difference 4 percentage points; approximate planned sample size {required} per arm. No optional stopping.

## Results

| Group | Users | Completions | Rate |
|---|---:|---:|---:|
| A | {n} | {a.sum()} | {p1:.2%} |
| B | {n} | {b.sum()} | {p2:.2%} |

Absolute difference: {100*diff:.2f} percentage points. Relative lift: {diff/p1:.2%}. Two-proportion pooled z test: z={z:.3f}, two-sided p={p:.6f}. Approximate unpooled Wald 95% confidence interval for difference: [{100*lo:.2f}, {100*hi:.2f}] percentage points.

## Decision and limitations
{'Reject the null of equal conversion rates at alpha 0.05.' if p<.05 else 'Do not reject the null at alpha 0.05.'} The observed difference is an illustration of the method, not evidence that a real onboarding change works. In a real experiment randomize eligible users, persist assignment, analyze intention-to-treat, monitor sample-ratio mismatch and missing outcomes, predefine observation window and guardrails (errors, retention), and verify instrumentation before rollout. Guardrails were not simulated or measured. No company data was used.

## Reproduce
Use the pinned requirements and run experiment.py.
'''
(OUT/'results.md').write_text(report, encoding='utf-8')
