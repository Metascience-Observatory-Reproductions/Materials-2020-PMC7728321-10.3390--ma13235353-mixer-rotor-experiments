"""How unusual are the stream positions in replay.py? For each column of Table 6, fit
value = a + b * u by least squares to every run of 30 consecutive draws u of MATLAB's default
stream (NumPy RandomState(5489)), at every start position from 0 to 19,970, and report the
largest residual of the best and the second-best start positions.

Half the printed rounding step is 0.005 (Mooney), 0.0005 (density) and 0.05 (carbon black), so
a start position whose largest residual is about that size reproduces the printed values.

Run:  python scan_offsets.py      (numpy only; about a minute)
"""

import csv
from pathlib import Path

import numpy as np
from numpy.lib.stride_tricks import sliding_window_view

HERE = Path(__file__).resolve().parent
rows = [r for r in csv.DictReader(open(HERE / "table6.csv", encoding="utf-8")) if r["Serial Number"].isdigit()]
cols = [c for c in rows[0] if c != "Serial Number"]

U = sliding_window_view(np.random.RandomState(5489).random_sample(20000), 30)   # (19971, 30)
Uc = U - U.mean(1, keepdims=True)
for c in cols:
    y = np.array([float(r[c]) for r in rows])
    yc = y - y.mean()
    b = (Uc @ yc) / (Uc * Uc).sum(1)
    a = y.mean() - b * U.mean(1)
    resid = np.abs(y - (a[:, None] + b[:, None] * U)).max(1)
    o = np.argsort(resid)[:2]
    print(f"{c}\n   best start {o[0]}: a = {a[o[0]]:.4f}, b = {b[o[0]]:.4f}, largest residual {resid[o[0]]:.4f}"
          f"\n   next best start {o[1]}: largest residual {resid[o[1]]:.4f}")
