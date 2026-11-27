# Computational Workflow

## 1. Overview

This project employs an integrated structure-based computational drug discovery workflow to identify and optimise natural product-derived compounds targeting the TEAD1 palmitoylation pocket.

The workflow combines molecular informatics, ligand preparation, pharmacophore screening, molecular docking, binding free-energy estimation, ADMET prediction and generative molecular design.

## 2. Natural Product Database Acquisition

The LOTUS natural product database was selected as the primary chemical library.

**Database:** LOTUS_2021_03

**Input format:** SDF and TSV

The initial dataset contained 276,518 molecular records.

RDKit was used to:
- Parse molecular structures.
- Assess structure validity.
- Identify duplicate structures.
- Calculate molecular descriptors.
- Prepare molecular structures for subsequent screening.

Duplicate analysis was performed using canonical isomeric SMILES.

The analysis identified:
- 137,743 unique structures when stereochemistry was ignored.
- 137,746 unique structures when stereochemistry was preserved.

## 3. Molecular Descriptor Calculation and Filtering

RDKit was used to calculate the following molecular descriptors:

- Molecular weight (MW).
- Lipophilicity (LogP).
- Topological polar surface area (TPSA).
- Hydrogen bond donors (HBD).
- Hydrogen bond acceptors (HBA).
- Rotatable bonds.

The following physicochemical filters were applied:

| Descriptor | Selection criterion |
|---|---|
| HBD | ≤ 5 |
| HBA | ≤ 10 |
| Rotatable bonds | ≤ 10 |
| LogP | ≤ 5 |
| TPSA | ≤ 150 Å² |
| Molecular weight | < 600 Da |

Following filtering, 70,250 compounds were retained.

## 4. Three-Dimensional Ligand Preparation

RDKit was employed for three-dimensional molecular structure generation and optimisation.

The workflow involved:
1. Generation of three-dimensional conformations.
2. MMFF94s molecular mechanics optimisation.
3. Batch-based processing.
4. Quality assessment and preparation reporting.

The 70,250 compounds were processed in 71 batches.

Preparation outcomes:

- 70,231 successful 3D embeddings.
- 70,208 MMFF94s optimisations.
- 23 compounds without available MMFF parameters.
- 19 failed compounds.

The successful preparation rate for 3D embedding was approximately 99.97%.

## 5. Protein Structure Selection and Preparation

The experimental TEAD1 structure was obtained from the Protein Data Bank.

**PDB ID:** 9FZA

The structure contains TEAD1 and its associated YAP1 binding partner, together with a reference inhibitor.

Protein preparation was performed using Schrödinger Maestro and Protein Preparation Wizard.

The selected receptor was chain A.

The reference inhibitor A1IHH was used to define the binding region.

The prepared protein structure was used for subsequent receptor grid generation.

## 6. Receptor Grid Generation

A receptor grid was generated using the reference inhibitor to define the binding pocket.

The grid centre coordinates were:

- X: -13.00
- Y: -6.52
- Z: 21.69

The generated receptor grid was subsequently used for Glide molecular docking.

## 7. Structure-Based Pharmacophore Screening

A structure-based pharmacophore hypothesis was developed using the TEAD1–inhibitor complex.

**Reference structure:** PDB 9FZA

**Reference ligand:** A1IHH

The Phase module of Schrödinger was used for pharmacophore development and screening.

The prepared LOTUS ligand database was converted into a Phase database using five conformers per input structure.

A total of 70,231 compounds were screened.

The pharmacophore screening identified 154 hits.

## 8. Ligand Preparation for Molecular Docking

The 154 pharmacophore hits were exported for LigPrep preparation.

The LigPrep workflow included:
- Tautomer generation.
- Retention of specified stereochemistry.
- Generation of possible ionisation states.
- pH setting of 7.0 ± 2.0.

The preparation generated 416 structures from the 154 parent compounds.

## 9. Molecular Docking

Glide was used for molecular docking against the prepared TEAD1 receptor grid.

The docking workflow included:

1. High-Throughput Virtual Screening (HTVS).
2. Standard Precision (SP) docking.
3. Extra Precision (XP) docking.

The docking results were evaluated using Glide docking scores.

Multiple prepared states belonging to the same parent natural product were consolidated for lead comparison, retaining the best-scoring representative for each unique LOTUS identifier.

## 10. MM/GBSA Binding Free-Energy Estimation

MM/GBSA calculations were performed on the selected top 10 unique natural product candidates.

The purpose was to provide an additional computational assessment of protein–ligand binding energetics alongside the docking results.

The numerical results and comparison of the selected compounds will be documented in the results section of this repository.

## 11. Further Computational Evaluation

The subsequent stages of the project include:

- Detailed protein–ligand interaction analysis.
- ADMET prediction and assessment.
- Selection of promising lead compounds.
- REINVENT4-assisted molecular optimisation.
- Independent computational evaluation of generated analogues.
- Molecular dynamics simulations when adequate computational resources become available.

## 12. Reproducibility and Limitations

The project uses Python scripts and documented computational procedures to support reproducibility.

Large raw chemical databases, intermediate ligand files and proprietary Schrödinger output files are maintained separately from the public GitHub repository.

Computational predictions are preliminary and require appropriate experimental validation.

Docking scores and MM/GBSA estimates do not independently establish biological activity or functional TEAD1 inhibition.