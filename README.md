# PMMA foam homogenization

[Download the numerical dataset and code](04_Supplement.zip) · [Browse the 750-case table](cases.csv)

The archive contains 750 accepted periodic FEM records, geometry inputs and seeds, thermal and elastic tensors, statistical diagnostics, mesh and cell-size checks, a laminate benchmark, and inverse design scripts. Extract it and read README.txt for the directory layout and instructions. The CSV is a convenience copy of revision/cases.csv. Conductivity is in W/(m K), modulus in GPa, diameter in micrometres and porosity in fractions.

The two candidate20 scripts here are an extension. Copy both into the extracted revision directory and run run_candidate20.ps1 with PowerShell and Ubuntu-24.04 on WSL with the FEniCSx dependencies. They target replicates 1–10 for the two candidate designs. Their fine-mesh results are not included in this snapshot. These simulations do not constitute experimental validation.

Archive SHA-256: 5e54bf170bd095ebe07355c58c7b60c08b2f29ed98e56d12410fd765e5c9faf6
