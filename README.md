# Reproducing data in "Numerical Optimization Simulation of Synchronous Four-Wing Rotor" with a random number generator

**Summary**

- All six columns of Table 6, the paper's experimental comparison of the rotor before and after
  optimization (Mooney viscosity, density and carbon black dispersion, 30 rows each), equal
  draws from MATLAB's default random stream (Mersenne Twister, seed 5489) mapped linearly onto a
  round range: 179 of the 180 data cells reproduce at the printed precision.
- The table's 18 summary cells (mean μ, standard deviation σ and coefficient of variation C.V)
  are all reproduced from the unrounded draws. Four of them do not follow from the printed
  values themselves.
- The paper presents Table 6 as "Experimental data" from rubber samples measured on named
  instruments. It does not say that any values were simulated.
- The blocks follow the table's column order (stream positions 2070–2129, 2250–2309,
  3234–3293), consistent with one MATLAB session drawing them in sequence.

## Paper

Wang K., Liu H., Chang T., Han D., Pan Y., Wang C., Bian H. "Numerical Optimization Simulation
of Synchronous Four-Wing Rotor." *Materials* 2020, 13(23), 5353.
[doi:10.3390/ma13235353](https://doi.org/10.3390/ma13235353) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC7728321). Received 19 Oct 2020, published
25 Nov 2020.

## Table

**Table 6**, "Experimental data from the synchronous rotor before and after optimization": 30
numbered rows, with the Mooney viscosity (ML1+4), density (g/cm³) and carbon black dispersion of
samples mixed with each rotor, then rows μ, σ and C.V. It has no footnotes.

What the paper says about the values (section 4.4, "Comparative Experimental Study"):

- Section 4.4.1: "Five groups of experiments were performed on the rotors before and after
  optimization."
- Section 4.4.2: "60 test samples from each of the five groups of rubber compounds were mixed to
  form 60 random samples, and then the Mooney viscosity, density, and carbon black dipersion of
  the test samples were analyzed. Among them, the density and carbon black dispersion of each
  sample were tested five times, and the median value was taken." The instruments are named: a
  Mooney viscometer "model Premier MV produced by Alpha Company", a hydrometer "model Percisa XB
  220A", and a carbon black dispersion meter "model DisperGRADER".
- Section 4.4.3: the data "reveal that the coefficients of
  variation of the experimental samples of the optimized rotor are lower than those of the
  optimized front rotor in varying degrees", and "the rubber processed with the optimized rotor
  has a lower average Mooney viscosity and a higher carbon black dispersion".
- No data availability statement or supplementary files. The programs were written "Using
  MATLAB software" (abstract).

## Finding

Every column of Table 6 is reproduced by these lines run in a fresh MATLAB session:

```matlab
rng('default')                          % MATLAB's startup state: Mersenne Twister, seed 5489
rand(2070,1);                           % 2070 earlier draws, use unknown
mooney_opt     = 80.9 + 6.5*rand(30,1); % "Mooney of Optimized Rotor (ML1+4)"
mooney_before  = 82.8 + 9.5*rand(30,1); % "Mooney of the Rotor Before Optimization (ML1+4)"
rand(120,1);                            % 120 draws not found in the paper
density_opt    = 1.10 + 0.06*rand(30,1);% "Density of the Optimized Rotor (g/cm3)"
density_before = 1.10 + 0.10*rand(30,1);% "The Density of the Rotor Before Optimization (g/cm3)"
rand(924,1);                            % 924 draws not found in the paper
cb_opt         = 7.8 + 0.7*rand(30,1);  % "Carbon Black Dispersion of the Optimized Rotor"
cb_before      = 7.0 + 1.2*rand(30,1);  % "Carbon Black Dispersion of the Rotor Before Optimization"
% each column rounded to 2 (Mooney), 3 (density) or 1 (carbon black) decimals;
% mu = mean, sigma = std (n - 1), C.V = sigma/mu, from the unrounded values
```

- **Ranges.** Each column is uniform on a round interval: Mooney 80.9–87.4 (optimized) and
  82.8–92.3 (before); density 1.10–1.16 and 1.10–1.20; carbon black dispersion 7.8–8.5 and
  7.0–8.2. The "before" interval is the wider one in every pair, giving the optimized rotor
  the lower C.V that section 4.4.3 reports.
- **Precision.** 2 decimals (Mooney), 3 (density), 1 (carbon black). Cells printed without
  trailing zeros ("83.8", "8") reproduce at the column's full precision.
- **Stream positions.** Each pair is adjacent: Mooney 2070–2129, density 2250–2309, carbon
  black 3234–3293.
- **Uniqueness.** `scan_offsets.py` fits value = a + b × draw at every start position from 0
  to 19,970. Each column has one start position whose largest residual is about half the rounding
  step; the next best ranges from 0.0255 (density, optimized) to 3.96 (Mooney, before).
- **Summary rows.** μ, σ (sample SD, MATLAB's `std`) and C.V computed from the unrounded draws
  equal all 18 printed summary cells (see observation 1 below).
- **One cell does not reproduce.** Row 21 of "The Density of the Rotor Before Optimization":
  printed 1.111, generated 1.110482 (1.110 when rounded).
- The paper does not say that any of these values were simulated.

Run `python replay.py` (NumPy only) or `octave --no-gui --quiet replay.m`. Both regenerate the
table in one pass and compare every cell; `replay.py` writes `compare.csv` and prints

```
197 of 197 claimed cells of Table 6 reproduced at the printed precision.
```

(179 data plus 18 summary cells; the row 21 density cell is reported separately).

## Published vs generated values

Table 6 of the paper, with its own column names: rows 1–3, 21, 29–30 and the summary rows.
"pub." is the printed value and "gen." is the generator's value from the recipe above, rounded
to the column's decimals (summary rows: to the decimals printed). `compare.csv` has every row,
the unrounded values and the differences. The only differing pair is row 21 of the density
column before optimization.

<table>
  <thead>
    <tr>
      <th rowspan="2">Serial Number</th>
      <th colspan="2">Mooney of Optimized Rotor (ML1+4)</th>
      <th colspan="2">Mooney of the Rotor Before Optimization (ML1+4)</th>
      <th colspan="2">Density of the Optimized Rotor (g/cm<sup>3</sup>)</th>
      <th colspan="2">The Density of the Rotor Before Optimization (g/cm<sup>3</sup>)</th>
      <th colspan="2">Carbon Black Dispersion of the Optimized Rotor</th>
      <th colspan="2">Carbon Black Dispersion of the Rotor Before Optimization</th>
    </tr>
    <tr>
      <th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th>
    </tr>
  </thead>
  <tbody>
    <tr><td>1</td><td>87.16</td><td>87.16</td><td>92.16</td><td>92.16</td><td>1.109</td><td>1.109</td><td>1.134</td><td>1.134</td><td>8.2</td><td>8.2</td><td>7.4</td><td>7.4</td></tr>
    <tr><td>2</td><td>81.46</td><td>81.46</td><td>88.12</td><td>88.12</td><td>1.135</td><td>1.135</td><td>1.185</td><td>1.185</td><td>8.4</td><td>8.4</td><td>7.2</td><td>7.2</td></tr>
    <tr><td>3</td><td>84.15</td><td>84.15</td><td>91.67</td><td>91.67</td><td>1.104</td><td>1.104</td><td>1.125</td><td>1.125</td><td>7.9</td><td>7.9</td><td>7.9</td><td>7.9</td></tr>
    <tr><td>…</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
    <tr><td>21</td><td>81.93</td><td>81.93</td><td>89.89</td><td>89.89</td><td>1.120</td><td>1.120</td><td>1.111</td><td>1.110</td><td>8</td><td>8.0</td><td>8</td><td>8.0</td></tr>
    <tr><td>…</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
    <tr><td>29</td><td>83.51</td><td>83.51</td><td>87.74</td><td>87.74</td><td>1.102</td><td>1.102</td><td>1.112</td><td>1.112</td><td>8.4</td><td>8.4</td><td>7.8</td><td>7.8</td></tr>
    <tr><td>30</td><td>85.01</td><td>85.01</td><td>83.36</td><td>83.36</td><td>1.150</td><td>1.150</td><td>1.115</td><td>1.115</td><td>8</td><td>8.0</td><td>7.7</td><td>7.7</td></tr>
    <tr><td>μ</td><td>84.49</td><td>84.49</td><td>88.4</td><td>88.4</td><td>1.131</td><td>1.131</td><td>1.141</td><td>1.141</td><td>8.1</td><td>8.1</td><td>7.7</td><td>7.7</td></tr>
    <tr><td>σ</td><td>1.92</td><td>1.92</td><td>2.86</td><td>2.86</td><td>0.0189</td><td>0.0189</td><td>0.0306</td><td>0.0306</td><td>0.19</td><td>0.19</td><td>0.33</td><td>0.33</td></tr>
    <tr><td>C.V</td><td>2.28%</td><td>2.28%</td><td>3.23%</td><td>3.23%</td><td>1.67%</td><td>1.67%</td><td>2.68%</td><td>2.68%</td><td>2.31%</td><td>2.31%</td><td>4.24%</td><td>4.24%</td></tr>
  </tbody>
</table>

## Supporting observations (`python checks.py`)

1. **The summary rows follow from the unrounded draws, not from the printed values.**
   Recomputed from the 30 printed values of each column, 14 of the 18 printed summary cells
   match. The four that do not are the C.V of "Mooney of Optimized Rotor" (printed 2.28%, from
   the printed values 2.27%), the C.V of "Carbon Black Dispersion of the Optimized Rotor"
   (2.31% vs 2.38%), and σ and C.V of "Carbon Black Dispersion of the Rotor Before
   Optimization" (0.33 vs 0.32, 4.24% vs 4.19%). All four equal the statistics of the
   unrounded draws (`replay.py`: 18 of 18).
2. **C.V uses the sample SD.** With the population SD the C.V values would be 2.24%, 3.18%,
   1.64%, 2.64%, 2.34% and 4.12%; none is printed.
3. **Coarse carbon black values.** At one decimal the optimized-rotor carbon black column takes
   only 7 distinct values (7.8 to 8.4) and the before-optimization column 12 (7.1 to 8.2).
4. **The text's comparisons hold for the table** (C.V 2.28% < 3.23%, 1.67% < 2.68%,
   2.31% < 4.24%; mean Mooney 84.49 < 88.40; mean carbon black dispersion 8.12 > 7.68).
5. **Number of rows.** 30 rows per column; the text describes five groups and 60 test samples.

## Beyond the screen's findings

The table screen flagged the two Mooney columns. `rngdetect screen` on the other four
(`screen/`) matched both density columns and the before-optimization carbon black column. The
optimized-rotor carbon black column (7 distinct values) was below the screen's threshold;
`scan_offsets.py` places it at 3234, directly before the block at 3264.

## Not explained

- **Row 21, density before optimization.** Printed 1.111; the generator gives 1.110482. The
  difference is one unit in the last printed digit; an edit or transcription change to this
  cell is one possible explanation.
- **The other draws.** What draws 0–2069, 2130–2249 (120 draws, the length of four 30-value
  columns) and 2310–3233 (924 draws) were used for is unknown.
- **Tables 2 and 3.** The PSO particle positions and fitness values are not reproduced by any
  indexed generator (`screen/`); they are short or integer-valued.

## Open checks

- Ask the authors and the journal for the instrument records behind Table 6 (Mooney viscometer,
  hydrometer and DisperGRADER outputs) and for how the 30 rows relate to the five groups and 60
  samples.
- An earlier version (a thesis by the first author at Qingdao University of Science and
  Technology, or a conference paper) was not found in one web search; Chinese thesis databases
  were not checked.
- Whether the PSO optimization in sections 3.1–3.2, written in MATLAB, ran in the same session
  as the draws before position 2070.

## Status

- Found with `rngdetect` version 0.1.0 (Europe PMC table screen, 2026-11-08).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why
  the values entered the paper.

## Technical notes

- MATLAB's `rand` after `rng('default')` gives the same doubles as
  `np.random.RandomState(5489).random_sample()`. In Octave, `replay.m` loads the same state from
  `mt19937_seed5489_state.txt` and prints the first two draws, 0.8147 and 0.9058.
- Stream positions are 0-based counts of `rand` doubles drawn after seeding.
- `scan_offsets.py` uses the first 20,000 draws. Its least-squares fit is free in a and b, so
  its largest residual can slightly exceed half the rounding step (0.0523 and 0.0518 for the
  carbon black columns) while the round parameters in the recipe reproduce every cell.

## About this reproduction

This repository documents one paper. A short script reproduces values that the paper presents
as data or results exactly from a standard random-number generator with a well-known seed. The
scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the authors probably used
that language), so you do not need to trust any detection tool: run them and compare the output
with the published values.

The match was replayed independently and reviewed against the paper's text. The scripts and
this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
cell it reports as reproduced equals the published value, and any published cell that does not
reproduce is listed under "Not explained".

**Reading it.** A reproduced column shows that the published numbers equal a generator's
output. It does not show how they got there. There can be innocent explanations, such as a
placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
anonymisation. The sections above state what the paper says about the values and what is still
unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | Table 6, column 'Mooney of Optimized Rotor (ML1+4)' | `np.random.seed(5489)`, then `80.9 + 6.5 * np.random.random_sample(2100)` | `rng('default')`, then `80.9 + 6.5 * rand(2100, 1)` | 2070–2099 | 30 of 30 |
| F1B2 | Table 6, column 'Mooney of the Rotor Before Optimization (ML1+4)' | `np.random.seed(5489)`, then `82.8 + 9.5 * np.random.random_sample(2130)` | `rng('default')`, then `82.8 + 9.5 * rand(2130, 1)` | 2100–2129 | 30 of 30 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **MATLAB.** `rng(seed); rand` gives the same stream as NumPy's `RandomState(seed).random_sample`;
  `rng('default')` is seed 5489. `replay.m` runs in MATLAB and in GNU Octave (Octave loads the
  MT19937 state file).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this write-up |
| `table6.csv` | Table 6 as published (30 rows and the μ, σ, C.V rows), transcribed from the article XML |
| `replay.py` | regenerates Table 6 with NumPy and compares every cell; writes `compare.csv`; exits non-zero on any mismatch |
| `replay.m`, `mt19937_seed5489_state.txt` | the same recipe in MATLAB / GNU Octave, and the Octave state file for MATLAB's default stream |
| `checks.py` | consistency checks that need no generator |
| `scan_offsets.py` | fits every column at every start position in the first 20,000 draws |
| `compare.csv` | published value, generated value (the generator's exact output) and diff (published − generated), per column |
| `screen/` | `rngdetect screen` inputs and outputs for columns and tables the findings did not cover |
| `requirements.txt` | `numpy` |
| `sources/` | downloaded material for local reference; not committed (see `.gitignore`) |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
python scan_offsets.py
octave --no-gui --quiet replay.m
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated** (Funding). "This research was funded by Key Technology and Equipment for Intelligent Green Manufacturing of Rubber Products, grant number ZR2016XJ003; Natural Science Foundation of Shandong Province, grant number ZR2019BEE056; Polymer Material Intelligent Manufacturing Innovation Team, grant number 2019KJB007; and Key R&D Plan of Shandong Province, grant number 2019GGX102018."

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.
