"""Regenerate Table 6 of PMC7728321 from MATLAB's default random stream.

Paper: Wang K., et al., "Numerical Optimization Simulation of Synchronous Four-Wing Rotor",
Materials 2020, 13(23), 5353. https://doi.org/10.3390/ma13235353

MATLAB's `rand` at startup (equivalently `rng('default')`) is the Mersenne Twister seeded with
5489, and each double is built from two 32-bit outputs exactly as NumPy's legacy
`RandomState.random_sample` builds it. So `np.random.RandomState(5489).random_sample()` gives the
same doubles as MATLAB's `rand` in a fresh session. `replay.m` is the MATLAB / Octave version.

The script draws the six columns of Table 6 in one pass, rounds each to the decimals of its
column (2 for Mooney, 3 for density, 1 for carbon black dispersion), and compares all 180 data cells. It also recomputes the table's mean (mu), standard
deviation (sigma) and coefficient of variation (C.V) rows from the unrounded draws.

Run:  python replay.py      (needs only numpy; exits non-zero if any claimed cell fails)
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sci = lambda d: "0" if d == 0 else f"{d:.2e}"   # published minus generated

# --- the generating recipe ---------------------------------------------------------------
rs = np.random.RandomState(5489)                 # MATLAB: rng('default')  (or a fresh session)
rs.random_sample(2070)                           # 2070 earlier draws, use unknown
gen = {}
gen["mooney_opt"] = 80.9 + 6.5 * rs.random_sample(30)       # draws 2070-2099
gen["mooney_before"] = 82.8 + 9.5 * rs.random_sample(30)    # draws 2100-2129
rs.random_sample(120)                            # draws 2130-2249, not found in the paper
gen["density_opt"] = 1.10 + 0.06 * rs.random_sample(30)     # draws 2250-2279
gen["density_before"] = 1.10 + 0.10 * rs.random_sample(30)  # draws 2280-2309
rs.random_sample(924)                            # draws 2310-3233, not found in the paper
gen["cb_opt"] = 7.8 + 0.7 * rs.random_sample(30)            # draws 3234-3263
gen["cb_before"] = 7.0 + 1.2 * rs.random_sample(30)         # draws 3264-3293

COLS = {   # short name -> (column of table6.csv, decimals printed in the data rows)
    "mooney_opt": ("Mooney of Optimized Rotor (ML1+4)", 2),
    "mooney_before": ("Mooney of the Rotor Before Optimization (ML1+4)", 2),
    "density_opt": ("Density of the Optimized Rotor (g/cm3)", 3),
    "density_before": ("The Density of the Rotor Before Optimization (g/cm3)", 3),
    "cb_opt": ("Carbon Black Dispersion of the Optimized Rotor", 1),
    "cb_before": ("Carbon Black Dispersion of the Rotor Before Optimization", 1),
}
# Data cells that do not reproduce at the printed precision; listed under "Not explained".
NOT_CLAIMED = {("21", "density_before")}

# --- summary rows: mean, sample SD (n - 1, MATLAB's std) and C.V = sigma / mu, in percent,
# --- computed from the UNROUNDED draws
summ = {"μ": {}, "σ": {}, "C.V": {}}
for c, g in gen.items():
    summ["μ"][c] = g.mean()
    summ["σ"][c] = g.std(ddof=1)
    summ["C.V"][c] = 100 * g.std(ddof=1) / g.mean()

# --- compare with the published table ----------------------------------------------------
rows = list(csv.DictReader(open(HERE / "table6.csv", encoding="utf-8")))
out = []
tally = {"data": [0, 0], "summary": [0, 0]}
misses = []
for r in rows:
    sn = r["Serial Number"]
    is_data = sn.isdigit()
    row = {"Serial Number": sn}
    for c, (col, dec) in COLS.items():
        text = r[col].strip()
        p = float(text.rstrip("%"))
        if is_data:
            g = float(gen[c][int(sn) - 1])
        else:
            g = float(summ[sn][c])
        # data rows: the column's decimals (the paper drops trailing zeros, e.g. "83.8", "8");
        # summary rows: the decimals as printed
        d = dec if is_data else (len(text.rstrip("%").split(".")[1]) if "." in text else 0)
        ok = abs(round(g, d) - p) < 1e-9
        row[f"{c}_published"] = text
        row[f"{c}_generated"] = repr(g)
        row[f"{c}_diff"] = sci(p - g)
        kind = "data" if is_data else "summary"
        if (sn, c) in NOT_CLAIMED:
            print(f"not claimed: row {sn}, {col}: published {text}, generated {g:.6f}")
            continue
        tally[kind][0] += ok
        tally[kind][1] += 1
        if not ok:
            misses.append((sn, col, text, g))
    out.append(row)

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

for sn, col, text, g in misses:
    print(f"MISMATCH row {sn}, {col}: published {text}, generated {g!r}")
print(f"data cells (rows 1-30, 6 columns): {tally['data'][0]} of {tally['data'][1]} claimed cells reproduced "
      f"({len(NOT_CLAIMED)} cell not claimed)")
print(f"summary rows (mu, sigma, C.V from the unrounded draws): {tally['summary'][0]} of {tally['summary'][1]} reproduced")
ok = tally["data"][0] + tally["summary"][0]
n = tally["data"][1] + tally["summary"][1]
print(f"\n{ok} of {n} claimed cells of Table 6 reproduced at the printed precision.")
sys.exit(0 if ok == n else 1)
