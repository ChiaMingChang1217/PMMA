# PMMA foam study

[Download all numerical data and code in one ZIP](https://github.com/ChiaMingChang1217/PMMA/raw/refs/heads/main/PMMA-study.zip)

This page summarizes the evidence for the article on periodic thermal and elastic homogenization of stochastic PMMA foams. The single download includes all four stages. Extract it once. No other downloads or folder merging are needed to inspect the results. The journal Supplement contains Figures S1–S9.

## Design decisions

The original limits and the exploratory scenario answer different questions. A packing qualifies only when it meets both the conductivity ceiling and the modulus floor.

| Case | Conductivity ceiling (W/m/K) | Modulus floor (GPa) | Original candidates at production resolution | Same candidates after refinement | New fine-mesh packings |
|---|---:|---:|---:|---:|---:|
| A | 0.126 | 1.50 | 10/10 | 0/10 | 0/54 |
| B | 0.145 | 1.85 | 10/10 | 0/10 | 0/54 |

For Figure 13, we used three seeds at each of 18 combinations of pore diameter (35, 40 and 45 µm) and target porosity (27–29% and 37–39% in one percentage point steps). These additional simulations were excluded from surrogate fitting.

| Case | First equal relaxation admitting one packing | Qualifying at 1.5% | Conditions with all three seeds qualifying at 1.5% |
|---|---:|---:|---|
| A | 1.096% | 9/54 | All three diameters at 37% |
| B | 0.332% | 14/54 | All three diameters at 28%, plus 35 µm at 29% |

We chose 1.5% after inspecting the curves. The ceiling rises and the floor falls by that fraction of their respective original values. Three successes cannot establish reliability. The two additional qualifying B packings were at 40 µm and 29%.

## Numerical checks

For Figures 11–12, 12 packings were evaluated on three voxel grids (48³, 72³ and 96³), giving 36 grid calculations and 324 load records. At 96³, the mean paired differences relative to refined FEM were −5.01% for conductivity and −9.34% for modulus. Both implementations rejected the six shared candidate packings. These comparisons assess numerical sensitivity. No experimental measurements are included.

The cell-size study used five packings per condition. For 50 µm pores, the largest absolute changes in mean conductivity and modulus between 200 and 300 µm cells were 0.321% and 0.536%. The five-level mesh study used six fixed packings. Supplementary Figures S1–S5 cover the laminate check, cell size, refinement, diameter contrasts and porosity overlap.

## Statistics and models

The original sample comprised 750 simulations (five diameters × five porosities × 30 packings). We held out whole design conditions for surrogate comparisons. The six-feature model showed no consistent selection advantage over the porosity baseline. Adjusted diameter ranges remained below 0.83%. Limited porosity overlap and mesh sensitivity restrict interpretation of statistically significant contrasts.

<details>
<summary>Where to find individual records inside the single download</summary>

Paths below start in the revision folder. See README.txt at the archive root for the original workflow. Conductivity is in W/(m K). Summary moduli are in GPa. Raw fields ending in _pa use Pa.

| Evidence | Location |
|---|---|
| Original responses and descriptors | cases.csv |
| Statistical checks and contrasts | diagnostics.csv and conditional.csv |
| Cell sizes and mesh settings | size_intervals.csv and audit150.csv |
| Refinement and benchmark checks | fine12, paired24 and benchmark |
| Original design screening and held-out models | inverse_design |
| Twenty matched retests | candidate20/screening.csv |
| Cross-method comparison and individual loads | independent/full_summary.csv and independent/load_audit.csv |
| New packings and success by design | screen54/results.csv and screen54/triplicates.csv |
| Threshold grids and exact breakpoints | screen54/figure13/sensitivity.csv and minimum.csv |

Run figure13.py from revision with Python, NumPy and Matplotlib to reproduce Figure 13 from the saved records. The archive root contains additional instructions for the voxel and 54-packing studies. Earlier separate downloads are retained on GitHub for version history.

</details>