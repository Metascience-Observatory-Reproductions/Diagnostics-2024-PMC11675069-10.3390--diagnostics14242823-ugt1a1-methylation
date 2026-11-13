"""Consistency checks for Aslan et al. (2024), Diagnostics 14(24): 2823.

Recomputes the paper's summaries (Results, Discussion, Figure 3 caption, Table 2) from Table 3
(`table3.csv`), using the printed values and, for % Methyln, the unrounded generated values (the
`generated` columns of `compare.csv`, written by `replay.py`). Run `python replay.py` first.
Item 6 searches the seed-42 stream for the Age and Sex columns.
"""

import csv
import re
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "table3.csv", encoding="utf-8")))
cmp_ = list(csv.DictReader(open(HERE / "compare.csv", encoding="utf-8")))
G = ("Normosmic", "Anosmic")
meth = {g: np.array([float(r[f"{g} % Methyln"]) for r in rows]) for g in G}
unr = {g: np.array([float(r[f"{g} % Methyln_generated"]) for r in cmp_]) for g in G}
age = {g: np.array([int(r[f"{g} Age"]) for r in rows]) for g in G}
male = {g: np.array([r[f"{g} Sex"] == "Male" for r in rows]) for g in G}

print("1. Medians (Results: 'The median % methylation in normosmic COVID-19 patients, 31.3%, ...")
print("   anosmic ... 21.4%'; generator means 31.3 and 21.4)")
for g in G:
    print(f"   {g}: Table 3 median {np.median(meth[g]):.2f} (unrounded generated {np.median(unr[g]):.3f})")
d_med = np.median(meth["Normosmic"]) - np.median(meth["Anosmic"])
print(f"   difference of Table 3 medians {d_med:.1f} points ({100 * d_med / np.median(meth['Normosmic']):.1f}% of the "
      f"normosmic median); 31.3 - 21.4 = {31.3 - 21.4:.1f} points; 35.3 - 21.1 = {35.3 - 21.1:.1f} points "
      f"(Discussion means)")

print("\n2. Means and SDs (Discussion: 'anosmic mean ± SD 21.1 ± 5.3%, normosmic 35.3 ± 12.4%';")
print("   Figure 3 caption: 35.3% and 21.0%)")
for g in G:
    print(f"   {g}: Table 3 mean {meth[g].mean():.2f} ± SD {meth[g].std(ddof=1):.2f}, "
          f"range {meth[g].min():.1f}-{meth[g].max():.1f}; unrounded generated mean {unr[g].mean():.2f} ± "
          f"{unr[g].std(ddof=1):.2f}")
for g in G:
    zmax = np.max(np.abs(meth[g] - meth[g].mean()) / meth[g].std(ddof=1))
    print(f"   {g}: largest |value - mean| / SD in Table 3 = {zmax:.2f}")

print("\n3. Methylation vs age, simple linear regression (Results: anosmic R2 = 0.118, p = 0.139;")
print("   normosmic R2 = 0.214, p = 0.040; normosmic without three outliers R2 = 0.009, p = 0.717)")
for g in G:
    r = stats.linregress(age[g], meth[g])
    print(f"   {g}: Table 3 R2 = {r.rvalue ** 2:.3f}, p = {r.pvalue:.3f}")
for a in G:
    for m in G:
        if a != m:
            r = stats.linregress(age[a], meth[m])
            print(f"   ({a} ages vs {m} methylation: R2 = {r.rvalue ** 2:.3f}, p = {r.pvalue:.3f})")
x, y = age["Normosmic"], meth["Normosmic"]
far = np.argsort(-np.abs(y - y.mean()))[:3]
keep = np.setdiff1d(np.arange(20), far)
r = stats.linregress(x[keep], y[keep])
print(f"   Normosmic without the 3 values furthest from the mean (rows {', '.join(str(i + 1) for i in sorted(far))}): "
      f"R2 = {r.rvalue ** 2:.3f}, p = {r.pvalue:.3f}")

print("\n4. Table 2 (Normosmic: M/F 6/14, age 17-56, 38.6 ± 11.4; Anosmic: 4/16, 26-26, 41.6 ± 9.5)")
for g in G:
    print(f"   Table 3 {g}: M/F {male[g].sum()}/{20 - male[g].sum()}, age {age[g].min()}-{age[g].max()}, "
          f"{age[g].mean():.2f} ± {age[g].std(ddof=1):.2f}")
w = stats.ttest_ind(age["Normosmic"], age["Anosmic"], equal_var=False)
print(f"   ages, unpaired t test with Welch's correction: p = {w.pvalue:.3f} (Results: p = 0.379)")
ct = [[int(male[g].sum()), int(20 - male[g].sum())] for g in G]
print(f"   sex {ct} (Results: p = 0.428, Fisher's exact test):")
print(f"     Fisher two-sided p = {stats.fisher_exact(ct)[1]:.3f}, one-sided p = "
      f"{min(stats.fisher_exact(ct, alternative='less')[1], stats.fisher_exact(ct, alternative='greater')[1]):.3f}; "
      f"chi-square p = {stats.chi2_contingency(ct, correction=False)[1]:.3f}, with Yates "
      f"{stats.chi2_contingency(ct)[1]:.3f}")

print("\n5. Normality and the group test (Methods: 'Non-parametric tests were used when normality tests")
print("   were not passed'; Results: Mann-Whitney test p < 0.0001)")
for g in G:
    sw = stats.shapiro(meth[g])
    print(f"   {g}: Shapiro-Wilk W = {sw.statistic:.3f}, p = {sw.pvalue:.3f}")
mw = stats.mannwhitneyu(meth["Normosmic"], meth["Anosmic"])
print(f"   Mann-Whitney U = {mw.statistic:.1f}, p = {mw.pvalue:.2e}")

print("\n6. Age and Sex against the seed-42 stream (after the 40 normal draws)")
best = 0
for g in G:
    for lo in range(10, 31):
        for hi in range(56, 81):
            for pre in (0, 20, 40):          # 0, 20 or 40 earlier integer draws
                rs = np.random.RandomState(42)
                rs.standard_normal(40)
                if pre:
                    rs.randint(lo, hi, pre)
                best = max(best, int((rs.randint(lo, hi, 20) == age[g]).sum()))
print(f"   randint(lo, hi, 20) for lo 10-30, hi 56-80, after 0/20/40 integer draws: "
      f"at most {best} of 20 ages equal")
rs = np.random.RandomState(42)
rs.standard_normal(40)
u = rs.random_sample(200)
sep = 0
for i in range(181):
    for g in G:
        uu = u[i:i + 20]
        m, f = uu[male[g]], uu[~male[g]]
        sep += m.max() < f.min() or m.min() > f.max()
print(f"   Sex as 'Male if u < p' (or u > p) on 20 consecutive uniforms at offsets 0-180: {sep} offsets fit")
print("   rngdetect screen of the four Age/Sex columns and the 40 ages pooled: see screen/*.json (no hits)")

print("\n7. Disclosure words in the article (needs the Europe PMC XML in sources/; skipped otherwise)")
xml = sorted((HERE / "sources").glob("*.xml")) if (HERE / "sources").is_dir() else []
if xml:
    body = xml[0].read_text(encoding="utf-8")
    body = body[:body.find("<ref-list")]          # the article text, without the reference list
    text = re.sub(r"<[^>]+>", " ", body)
    for w in ("simulat", "synthetic", "seed", "hypothetic", "illustrat", "random", "python", "numpy"):
        print(f"   {w}: {len(re.findall(w, text, re.I))} occurrence(s) outside the reference list")
else:
    print("   sources/ has no XML; skipped")
