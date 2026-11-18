# Reproducing data in "An Epigenetic Locus Associated with Loss of Smell in COVID-19" with a random number generator

## Summary

- All **40 "% Methyln" cells of Table 3** are reproduced: the per-patient UGT1A1 methylation
  values of 20 normosmic and 20 anosmic COVID-19 patients.
- The recipe is NumPy's legacy generator with seed 42: `normal(31.3, 5, 20)` for the normosmic
  column, then `normal(21.4, 5, 20)` for the anosmic column, each value printed to one decimal.
- The paper presents these values as DNA methylation measured by qPCR in blood samples from 40
  patients. No simulation is mentioned anywhere in the article.
- The medians stated in the Results (31.3% and 21.4%) are the generator's means, not the medians
  of Table 3 (30.1 and 20.1). The means and SDs in the Discussion (35.3 ± 12.4 and 21.1 ± 5.3)
  and the regression results do not follow from Table 3 either.
- The Age and Sex columns of Table 3 are not reproduced by any generator tried.

## Paper

Aslan E. S., White K., Meral G., Akcay Z. N., Altundag A., Gur S., Dokur M., Baktir M. A.,
Batur L. K. "An Epigenetic Locus Associated with Loss of Smell in COVID-19." *Diagnostics* 2024;
14(24): 2823. [doi:10.3390/diagnostics14242823](https://doi.org/10.3390/diagnostics14242823) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC11675069).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Table

**Table 3**, captioned "% Methylation for each patient.", has three columns (Age, Sex,
% Methyln) for each of two groups, Normosmic and Anosmic, with 20 rows. `table3.csv` is the
table as published, transcribed from the Europe PMC XML and checked against the article PDF (the
row number is added; the table has no patient identifier).

What the paper says about these values:

- Abstract: "We analysed DNA methylation patterns in blood samples from two carefully matched
  cohorts of 20 COVID-19 patients each".
- Methods, 2.3 Methylation Analysis: "Methylation at the target locus was assessed by qPCR using a
  Zymo Research OneStep qMethyl-PCR Kit (D5310)." and "The percent methylation across the target
  region was calculated according to the equation".
- Methods, 2.5 Statistical Analysis: "Data were analysed using GraphPad Prism 9.5.1."
- Results: "Methylation in the UGT1A1 locus for each patient is shown in Table 3 and differences
  between the two groups are shown in Figure 3."
- Data Availability Statement: "Enquiries for access to data should be addressed to Elif S Aslan".

The words simulated, synthetic, seed, hypothetical, illustrative and random do not occur in the
article text (`checks.py` item 7, which reads the article XML from `sources/` when it is
present).

## Finding

Both methylation columns are reproduced by one short program:

```python
import numpy as np
np.random.seed(42)
normosmic = np.random.normal(31.3, 5, 20)   # Table 3, Normosmic "% Methyln"
anosmic   = np.random.normal(21.4, 5, 20)   # Table 3, Anosmic "% Methyln"
# each value printed to one decimal, in draw order
```

- **Normosmic: 20 of 20 cells.** Normal draws with mean 31.3 and SD 5, stream positions 0–19.
- **Anosmic: 20 of 20 cells.** Normal draws with mean 21.4 and SD 5, stream positions 20–39,
  directly after the normosmic column.
- Row *k* is draw *k* − 1 of its column: the table lists the values in draw order.
- **The means.** With SD 5, every cell reproduces for a mean in [31.2974, 31.3115] (normosmic)
  and [21.3954, 21.4050] (anosmic). 31.3 and 21.4 are the only one-decimal values in them, and
  they are the medians the Results report.
- The article does not say that any of these values were simulated.

Run `python replay.py` (NumPy only). It regenerates every cell, writes `compare.csv`, exits
non-zero on any mismatch, and ends with:

    40 of 40 Table 3 % Methyln cells reproduced at the printed precision.

## Published vs generated values

Generated values are rounded to one decimal, as printed. `compare.csv` has the exact generated
values and the differences.

<table>
<tr><th rowspan="2">Row</th><th colspan="2">Normosmic % Methyln</th><th colspan="2">Anosmic % Methyln</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>1</td><td>33.8</td><td>33.8</td><td>28.7</td><td>28.7</td></tr>
<tr><td>2</td><td>30.6</td><td>30.6</td><td>20.3</td><td>20.3</td></tr>
<tr><td>3</td><td>34.5</td><td>34.5</td><td>21.7</td><td>21.7</td></tr>
<tr><td>4</td><td>38.9</td><td>38.9</td><td>14.3</td><td>14.3</td></tr>
<tr><td>5</td><td>30.1</td><td>30.1</td><td>18.7</td><td>18.7</td></tr>
<tr><td>6</td><td>30.1</td><td>30.1</td><td>22.0</td><td>22.0</td></tr>
<tr><td>7</td><td>39.2</td><td>39.2</td><td>15.6</td><td>15.6</td></tr>
<tr><td>8</td><td>35.1</td><td>35.1</td><td>23.3</td><td>23.3</td></tr>
<tr><td>9</td><td>29.0</td><td>29.0</td><td>18.4</td><td>18.4</td></tr>
<tr><td>10</td><td>34.0</td><td>34.0</td><td>19.9</td><td>19.9</td></tr>
<tr><td>11</td><td>29.0</td><td>29.0</td><td>18.4</td><td>18.4</td></tr>
<tr><td>12</td><td>29.0</td><td>29.0</td><td>30.7</td><td>30.7</td></tr>
<tr><td>13</td><td>32.5</td><td>32.5</td><td>21.3</td><td>21.3</td></tr>
<tr><td>14</td><td>21.7</td><td>21.7</td><td>16.1</td><td>16.1</td></tr>
<tr><td>15</td><td>22.7</td><td>22.7</td><td>25.5</td><td>25.5</td></tr>
<tr><td>16</td><td>28.5</td><td>28.5</td><td>15.3</td><td>15.3</td></tr>
<tr><td>17</td><td>26.2</td><td>26.2</td><td>22.4</td><td>22.4</td></tr>
<tr><td>18</td><td>32.9</td><td>32.9</td><td>11.6</td><td>11.6</td></tr>
<tr><td>19</td><td>26.8</td><td>26.8</td><td>14.8</td><td>14.8</td></tr>
<tr><td>20</td><td>24.2</td><td>24.2</td><td>22.4</td><td>22.4</td></tr>
</table>

## Supporting observations (`python checks.py`)

1. **The stated medians are the generator's means.** The Results give medians of 31.3% and
   21.4%. Table 3's medians are 30.10 and 20.10 (unrounded generated values: 30.129 and 20.106).
   31.3 and 21.4 are the `loc` arguments of the two `normal()` calls.
2. **The means and SDs in the text describe different numbers.** The Discussion gives "anosmic
   mean ± SD 21.1 ± 5.3%, normosmic 35.3 ± 12.4%", and the Figure 3 caption gives means of 35.3%
   and 21.0%. Table 3 gives 30.44 ± 4.80 (normosmic) and 20.07 ± 4.84 (anosmic). The Discussion's
   difference of "14%" is 35.3 − 21.1 = 14.2 points; Table 3's medians differ by 10.0 points.
3. **The regressions do not follow from Table 3.** The Results report R² = 0.118, p = 0.139
   (anosmic) and R² = 0.214, p = 0.040 (normosmic), and R² = 0.009, p = 0.717 for the normosmic
   group after "the three outliers were excluded". Regressing Table 3's methylation on its ages
   gives R² = 0.159, p = 0.082 (anosmic) and R² = 0.006, p = 0.751 (normosmic). No Table 3 value
   lies more than 2.20 SDs from its group mean (normosmic: 1.83).
4. **Table 2 swaps the group labels of Table 3.** Table 2's "Normosmic" row (M/F 6/14, ages
   17–56, 38.6 ± 11.4) matches Table 3's anosmic columns (6/14, 17–56, 38.60 ± 11.35), and its
   "Anosmic" row (4/16, "26–26", 41.6 ± 9.5) matches Table 3's normosmic columns (4/16, 26–56,
   41.55 ± 9.53). The Welch t test on Table 3's ages gives p = 0.379, as reported. For sex the
   Results report p = 0.428 (Fisher's exact test); the 4/16 vs 6/14 split gives 0.716 two-sided,
   0.358 one-sided, 0.465 by chi-square and 0.715 with Yates' correction.
5. **The Table 3 values pass normality tests.** The Methods say "Non-parametric tests were used
   when normality tests were not passed". Shapiro–Wilk gives p = 0.845 (normosmic) and 0.765
   (anosmic) for Table 3; the Results use a Mann–Whitney test (Table 3: p = 2.85e-06, consistent
   with the reported p < 0.0001).

## Published figures

By eye, Figures 3 and 4 do not plot the normosmic values of Table 3. Figure 4 shows three
normosmic points above 60% methylation, and Figure 3's normosmic whisker reaches about 65%; the
largest normosmic value in Table 3 is 39.2 (`checks.py` item 2). These three points fit the
Discussion's normosmic SD of 12.4 and the "three outliers" in the Results. The anosmic range in
Figure 3 (about 12 to 30) is close to Table 3's (11.6–30.7). The figures were not digitised.

## Not explained

- **Age and Sex columns.** Neither is reproduced. `checks.py` item 6 finds at most 4 of 20 ages
  equal for `randint(lo, hi, 20)` continuing the seed-42 stream, and no uniform threshold
  reproduces either Sex column. The `rngdetect` screen of the four columns and the 40 ages
  pooled finds no hit (`screen/`). They may be the patients' recorded ages and sexes.
- **The summaries in the text.** The Discussion's means and SDs, the Figure 3 caption's means,
  the regression results and the figures describe a data set with three high normosmic values
  that Table 3 does not contain. Which data they were computed from is not stated.
- **Sex test.** p = 0.428 was not reproduced from the 4/16 vs 6/14 split.
- **Age distributions.** The Results' "comparison of fits of the curves for normosmic vs. anosmic
  by least squares regression (p = 0.095)" was not recomputed; the method is not described in
  enough detail.

## Open checks

- The paper names GraphPad Prism 9.5.1 for the analysis; the generator stream is NumPy's.
  No code or software for producing Table 3 is mentioned.
- No earlier version was found: one web search found only the published article and a copy of
  the published version in the London Metropolitan University repository, which was not
  compared.

## Technical notes

- NumPy's legacy `normal(loc, scale, n)` is `loc + scale * standard_normal(n)` from the polar
  Box–Muller method, which produces normals in pairs. Both calls take an even number (20), so the
  second call starts at stream position 20 with no cached value. The screen labels this stream
  `numpy_legacy:normal:even`, seed 42.
- The kit below reads cells such as "29.0" and "22.0" with a rounding step of 1 (tolerance 0.5);
  `replay.py` compares the printed text to one decimal, so all 40 cells are held to 0.05.

## Status

- Found with `rngdetect` version 0.1.0 (Europe PMC table screen, 2026-11-08).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the
  values entered the paper.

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
| F1B1 | Table 3, column '% Methyln' | `np.random.seed(42)`, then `np.random.normal(31.3, 5, 20)` | — | 0–19 | 20 of 20 |
| F1B2 | Table 3, column '% Methyln' | `np.random.seed(42)`, then `np.random.normal(21.4, 5, 40)` | — | 20–39 | 20 of 20 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | the paper, the values, the generating recipe, checks, what is not explained, status |
| `table3.csv` | Table 3 as published (row, then Age, Sex, % Methyln for each group), from the Europe PMC XML |
| `replay.py` | regenerates the % Methyln columns with NumPy and compares every cell; writes `compare.csv`; exits non-zero on any mismatch |
| `checks.py` | recomputes the paper's medians, means, SDs, regressions and Table 2 from Table 3; searches the stream for Age and Sex; searches the article XML for disclosure words |
| `compare.csv` | per row and group: published value, generated value (exact), diff (published − generated) |
| `screen/` | the Age and Sex columns as screened, and the `rngdetect screen` output (no hits) |
| `requirements.txt` | `numpy`, `scipy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding). "This work was supported by Biruni University Scientific Research Coordination Unit (BIRATTO). Project Number: Biruni-BAP-2020-01-09."
