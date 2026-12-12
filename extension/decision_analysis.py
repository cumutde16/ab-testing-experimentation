"""Decision-science extension: synthetic portfolio only, no production evidence."""
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.stats import norm, chisquare

ROOT = Path(__file__).resolve().parents[1]
ALPHA = .05

def validate(df):
    required = {"user_id", "variant", "converted"}
    if not required.issubset(df.columns):
        raise ValueError("Missing required columns")
    if df.user_id.isna().any() or not df.user_id.is_unique:
        raise ValueError("Missing or duplicate user ID")
    if set(df.variant) != {"A", "B"} or not df.converted.isin([0, 1]).all():
        raise ValueError("Invalid variant or missing/nonbinary outcome")
    counts = df.variant.value_counts().reindex(["A", "B"]).to_numpy()
    return float(chisquare(counts).pvalue)

def analyze(a, b, na, nb):
    pa, pb = a/na, b/nb
    pooled = (a+b)/(na+nb)
    se0 = np.sqrt(pooled*(1-pooled)*(1/na+1/nb))
    p = float(2*norm.sf(abs(pb-pa)/se0)) if se0 else 1.
    se = np.sqrt(pa*(1-pa)/na+pb*(1-pb)/nb)
    lo, hi = pb-pa + np.array([-1, 1])*norm.ppf(.975)*se
    return dict(control=pa, treatment=pb, lift=pb-pa, p=p, lo=float(lo), hi=float(hi))

def required_n(baseline, mde, power=.8):
    target = baseline+mde
    mid = (baseline+target)/2
    return int(np.ceil((norm.ppf(.975)*np.sqrt(2*mid*(1-mid)) +
        norm.ppf(power)*np.sqrt(baseline*(1-baseline)+target*(1-target)))**2/mde**2))

def peeking(reps=20000, seed=2027):
    """Null simulation: ten equally spaced cumulative looks, 200 users/arm per look."""
    rng = np.random.default_rng(seed)
    n = np.arange(200, 2001, 200)
    a = rng.binomial(200, .2, (reps, 10)).cumsum(axis=1)
    b = rng.binomial(200, .2, (reps, 10)).cumsum(axis=1)
    pooled = (a+b)/(2*n)
    se = np.sqrt(pooled*(1-pooled)*2/n)
    z = np.divide((b-a)/n, se, out=np.zeros_like(se), where=se>0)
    p = 2*norm.sf(abs(z))
    return {"fixed_final": float((p[:,-1]<.05).mean()),
            "naive_any_look": float((p<.05).any(axis=1).mean()),
            "bonferroni_any_look": float((p<.005).any(axis=1).mean())}

def main():
    df = pd.read_csv(ROOT/"synthetic_users.csv")
    srm = validate(df)
    s = df.groupby("variant").converted.agg(["sum","count"])
    r = analyze(s.loc["A","sum"], s.loc["B","sum"], s.loc["A","count"], s.loc["B","count"])
    print("SRM p-value:", srm, "(balanced by construction; not evidence of live randomization)")
    print("Primary endpoint:", r)
    print("Required users per arm (80% power, baseline 20%):")
    for mde in [.01,.02,.025,.04]:
        print(f"  {mde:.1%}: {required_n(.2,mde):,}")
    print("Null simulation false-positive rates:", peeking())
    print("Illustrative economics: 100,000 eligible users, $10 incremental contribution per completion, $15,000 rollout cost")
    for label, effect in [("lower",r["lo"]),("estimate",r["lift"]),("upper",r["hi"])]:
        print(label, round(100000*10*effect-15000,2))
    print("Decision: no unconditional rollout; guardrails and live instrumentation not measured.")

if __name__ == "__main__":
    main()
