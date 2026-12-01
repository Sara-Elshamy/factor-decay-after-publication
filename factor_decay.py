"""Do published equity factors still pay after they are published?

Data: Kenneth R. French Data Library (US, monthly, value-weighted long-short factors):
Fama/French 5 factors (2x3) and the Momentum factor. Downloaded 2026-12-01.
For each factor I split the sample at its publication year and compare mean returns,
t-statistics and Sharpe ratios before vs after. Idea follows McLean & Pontiff (2016),
"Does Academic Research Destroy Stock Return Predictability?". Author: Sara Elshamy
"""
import io, sys
import numpy as np, pandas as pd
import matplotlib.pyplot as plt

def read_french(path):
    lines = open(path, encoding="latin-1").read().splitlines()
    start = next(i for i, l in enumerate(lines) if l.strip().startswith(",") or l.strip().lower().startswith(",mkt") or ("Mkt-RF" in l) or ("Mom" in l and "," in l))
    rows = []
    for l in lines[start + 1:]:
        if not l.strip() or not l.strip()[:6].isdigit() or len(l.split(",")[0].strip()) != 6:
            if rows: break
            continue
        rows.append(l)
    hdr = [h.strip() for h in lines[start].split(",")]
    df = pd.read_csv(io.StringIO("\n".join(rows)), header=None, names=["date"] + hdr[1:])
    df["date"] = pd.to_datetime(df["date"].astype(str), format="%Y%m")
    return df.set_index("date").astype(float) / 100.0

d = sys.argv[1] if len(sys.argv) > 1 else "data"
ff = read_french(f"{d}/F-F_Research_Data_5_Factors_2x3.csv")
mom = read_french(f"{d}/F-F_Momentum_Factor.csv")
F = ff.join(mom, how="inner")
mom_col = [c for c in F.columns if c.lower().startswith("mom")][0]

published = {  # factor: (label, first major publication year)
    "SMB": ("Size (Banz 1981)", 1981),
    "HML": ("Value (Fama & French 1992)", 1992),
    mom_col: ("Momentum (Jegadeesh & Titman 1993)", 1993),
    "RMW": ("Profitability (Novy-Marx 2013)", 2013),
    "CMA": ("Investment (Fama & French 2015)", 2015),
}

def stats(x):
    m = x.mean(); s = x.std(ddof=1); n = len(x)
    return {"months": n, "ann_mean_%": m * 1200 / 12 * 12, "t_stat": m / (s / np.sqrt(n)), "sharpe": m / s * np.sqrt(12)}

rows = []
for f, (lab, yr) in published.items():
    pre = F.loc[F.index.year <= yr, f]; post = F.loc[F.index.year > yr, f]
    a, b = stats(pre), stats(post)
    rows.append({"factor": lab, "sample": f"{F.index.min():%Y}-{yr}", **{f"pre_{k}": v for k, v in a.items()},
                 "post_sample": f"{yr+1}-{F.index.max():%Y}", **{f"post_{k}": v for k, v in b.items()},
                 "decline_%": (1 - b["ann_mean_%"] / a["ann_mean_%"]) * 100 if a["ann_mean_%"] > 0 else np.nan})
R = pd.DataFrame(rows)
pd.set_option("display.width", 200)
print(R[["factor", "sample", "pre_ann_mean_%", "pre_t_stat", "post_sample", "post_ann_mean_%", "post_t_stat", "decline_%"]]
      .to_string(index=False, float_format=lambda v: f"{v:6.2f}"))
print(f"\nAverage decline in mean return after publication: {R['decline_%'].mean():.0f}%  (McLean & Pontiff found ~32-58%)")

fig, ax = plt.subplots(figsize=(8, 3.8)); x = np.arange(len(R)); w = 0.38
ax.bar(x - w / 2, R["pre_ann_mean_%"], w, label="Before publication", color="#8aa")
ax.bar(x + w / 2, R["post_ann_mean_%"], w, label="After publication", color="#235")
ax.axhline(0, color="black", lw=0.8); ax.set_xticks(x); ax.set_xticklabels([l.split(" (")[0] for l in R["factor"]])
ax.set_ylabel("Annualized mean return (%)"); ax.legend(frameon=False)
ax.set_title(f"US equity factors before vs after publication (French data, to {F.index.max():%b %Y})")
fig.tight_layout(); fig.savefig("factor_decay.png", dpi=160); R.to_csv("factor_decay.csv", index=False)
