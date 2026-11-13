"""Regenerate the '% Methyln' columns of Table 3 of Aslan et al. (2024), Diagnostics 14(24): 2823,
with NumPy.

One program, seeded once, drawing in order:

    np.random.seed(42)
    normosmic = np.random.normal(31.3, 5, 20)   # stream positions 0-19
    anosmic   = np.random.normal(21.4, 5, 20)   # stream positions 20-39

Each value is then printed to one decimal. The script compares every '% Methyln' cell of
`table3.csv` (the table as published) with the generated value printed to one decimal, writes
`compare.csv`, and exits non-zero on any mismatch. The Age and Sex columns are not reproduced
(see README.md, "Not explained").
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent

np.random.seed(42)
gen = {
    "Normosmic % Methyln": np.random.normal(31.3, 5, 20),
    "Anosmic % Methyln": np.random.normal(21.4, 5, 20),
}

rows = list(csv.DictReader(open(HERE / "table3.csv", encoding="utf-8")))
assert len(rows) == 20

out, ok = [], {c: 0 for c in gen}
for i, r in enumerate(rows):
    rec = {"Row": r["Row"]}
    for col, g in gen.items():
        printed = r[col]
        value = float(g[i])
        if f"{value:.1f}" == printed:      # the printed cell is the generated value to 1 decimal
            ok[col] += 1
        else:
            print(f"  row {r['Row']}, {col}: published {printed}, generated {value!r}")
        d = float(printed) - value
        rec[f"{col}_published"] = printed
        rec[f"{col}_generated"] = repr(value)
        rec[f"{col}_diff"] = "0" if d == 0 else f"{d:.2e}"
    out.append(rec)

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

# Which means (loc) reproduce all 20 printed cells at SD 5? A printed cell p is reproduced when
# |loc + 5 * z - p| <= 0.05, so loc lies in an interval.
np.random.seed(42)
z = np.random.standard_normal(40)
for col, zz in (("Normosmic % Methyln", z[:20]), ("Anosmic % Methyln", z[20:])):
    p = np.array([float(r[col]) for r in rows])
    lo, hi = np.max(p - 0.05 - 5 * zz), np.min(p + 0.05 - 5 * zz)
    print(f"{col}: with SD 5, every cell reproduces for a mean in [{lo:.4f}, {hi:.4f}]")

for col in gen:
    print(f"{col}: {ok[col]} of {len(rows)} cells reproduced")
n_ok, n = sum(ok.values()), len(rows) * len(gen)
print(f"\n{n_ok} of {n} Table 3 % Methyln cells reproduced at the printed precision.")
sys.exit(0 if n_ok == n else 1)
