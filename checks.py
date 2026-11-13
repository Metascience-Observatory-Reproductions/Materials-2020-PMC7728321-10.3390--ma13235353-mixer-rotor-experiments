"""Consistency checks on Table 6 of PMC7728321 that need no random-number generator.

1. Recompute the table's mu, sigma and C.V rows from the 30 printed values of each column and
   compare them with the printed summary rows.
2. C.V recomputed from the printed (rounded) mu and sigma.
3. Ranges of each column and how many distinct values it takes.
4. The comparisons the Results text draws from the table.

Run:  python checks.py
"""

import csv
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "table6.csv", encoding="utf-8")))
cols = [c for c in rows[0] if c != "Serial Number"]
data = {c: np.array([float(r[c]) for r in rows if r["Serial Number"].isdigit()]) for c in cols}
printed = {r["Serial Number"]: {c: r[c] for c in cols} for r in rows if not r["Serial Number"].isdigit()}


def dec(text):
    t = text.rstrip("%")
    return len(t.split(".")[1]) if "." in t else 0


print("1. Summary rows recomputed from the 30 printed values (sample SD, n - 1)")
n_bad = 0
for c in cols:
    x = data[c]
    calc = {"μ": x.mean(), "σ": x.std(ddof=1), "C.V": 100 * x.std(ddof=1) / x.mean()}
    parts = []
    for k in ("μ", "σ", "C.V"):
        t = printed[k][c]
        p = float(t.rstrip("%"))
        ok = abs(round(calc[k], dec(t)) - p) < 1e-9
        n_bad += not ok
        parts.append(f"{k} printed {t:>7} recomputed {calc[k]:.4f}{'' if ok else '  <-- differs'}")
    print(f"   {c}\n      " + "\n      ".join(parts))
print(f"   {18 - n_bad} of 18 printed summary cells equal the statistics of the printed values; {n_bad} differ.")
pop = {c: 100 * data[c].std(ddof=0) / data[c].mean() for c in cols}
print("   C.V with the population SD (n) instead: " + ", ".join(f"{v:.2f}%" for v in pop.values()))

print("\n2. C.V recomputed from the printed (rounded) mu and sigma")
for c in cols:
    m, s = float(printed["μ"][c]), float(printed["σ"][c])
    print(f"   {c}: {s} / {m} = {100 * s / m:.2f}%  (printed {printed['C.V'][c]})")

print("\n3. Range and number of distinct values of each column (30 rows)")
for c in cols:
    x = data[c]
    print(f"   {c}: {x.min():g} to {x.max():g}, {len(np.unique(x))} distinct values")

print("\n4. Comparisons stated in the Results text (section 4.4.3)")
cv = {c: float(printed["C.V"][c].rstrip("%")) for c in cols}
for opt, before in ((cols[0], cols[1]), (cols[2], cols[3]), (cols[4], cols[5])):
    print(f"   C.V optimized {cv[opt]}% < before {cv[before]}%: {cv[opt] < cv[before]}")
print(f"   mean Mooney optimized {data[cols[0]].mean():.2f} < before {data[cols[1]].mean():.2f}: "
      f"{data[cols[0]].mean() < data[cols[1]].mean()}")
print(f"   mean carbon black dispersion optimized {data[cols[4]].mean():.2f} > before {data[cols[5]].mean():.2f}: "
      f"{data[cols[4]].mean() > data[cols[5]].mean()}")

print("\n5. Number of rows")
print(f"   Table 6 has {len(data[cols[0]])} numbered rows per column. Sections 4.4.1 and 4.4.2 describe five groups of"
      "\n   experiments per rotor and 60 test samples; the table and text do not say how 30 rows relate to them.")
