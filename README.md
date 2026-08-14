# Sb₂Te₃ Band Gap — SQL + Visualization

Small automation pipeline that loads a strain-dependent DFT dataset into SQLite, queries it, and produces a publication-style plot of how the band gap of monolayer Sb₂Te₃ shrinks under uniaxial strain — and how much further spin-orbit coupling (SOC) closes it.

Data comes from [sb2te3-band-extraction](https://github.com/SaysBen/sb2te3-band-extraction) (the pandas ETL step that parses raw Quantum ESPRESSO output); a copy of its `band_data.csv` output is checked in here so this repo runs standalone. Both are companions to [Sb2Te3-TDDFT-2DM](https://github.com/SaysBen/Sb2Te3-TDDFT-2DM), my portfolio copy of the reproducibility repository for:

> "Linear optical response of monolayer Sb₂Te₃ under uniaxial strain assessed by Time-Dependent Density Functional Theory", *2D Materials* (2026). DOI: [10.1088/2053-1583/ae1848](https://doi.org/10.1088/2053-1583/ae1848)

## What it does

`load_and_plot.py`:
1. Loads `band_data.csv` into a local SQLite database (`band_data.db`, table `band_gaps`) with `pandas.DataFrame.to_sql`.
2. Runs a SQL query against it (`SELECT strain_pct, soc, band_gap_eV FROM band_gaps ORDER BY soc, strain_pct`) as a sanity check and printed summary.
3. Plots band gap vs. strain, with and without SOC, with Matplotlib.

## Result

| Strain | Gap, no SOC (eV) | Gap, with SOC (eV) |
|---|---|---|
| 0% | 0.662 | 0.389 |
| 1% | 0.626 | 0.361 |
| 2% | 0.558 | 0.312 |
| 3% | 0.488 | 0.258 |
| 4% | 0.417 | 0.202 |
| 5% | 0.345 | 0.143 |

![Band gap vs strain](bandgap_vs_strain.png)

## How this relates to the paper's headline result

This is the QE/PBE single-particle DFT eigenvalue gap — a different quantity from the paper's actual reported optical gap, which is computed at the TDDFT level with hybrid functionals (B3LYP, Gau-PBE) and includes excitonic effects. Both decrease with strain, but the eV values aren't directly comparable across methods:

![Optical gap vs strain, TDDFT (from the paper)](fig3-optical-gap-vs-strain-tddft.png)

*From the manuscript: TDDFT optical gap vs. strain (B3LYP, Gau-PBE) — the actual published result. Full figure set in [Sb2Te3-TDDFT-2DM/figures-workflow/paper-figures](https://github.com/SaysBen/Sb2Te3-TDDFT-2DM/tree/main/figures-workflow/paper-figures).*

## Run it

```bash
pip install -r requirements.txt
python load_and_plot.py
```

## Stack

Python, pandas, SQLite (`sqlite3`, `pandas.DataFrame.to_sql`), Matplotlib.

## Author

Adonay Benjamín Culebro García — Physics Engineer, Data Science & HPC.
[GitHub](https://github.com/SaysBen) · [Portfolio](https://adonay-dev.vercel.app)
