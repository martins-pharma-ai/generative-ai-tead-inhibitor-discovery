
# Computational Workflow

## 1. Overview

This project employs an integrated structure-based computational drug discovery workflow to identify and optimise natural product-derived compounds targeting the TEAD1 palmitoylation pocket.

The workflow combines molecular informatics, ligand preparation, pharmacophore screening, molecular docking, MM/GBSA binding-energy estimation, ADMET prediction and REINVENT4-assisted molecular optimisation.

## 2. Natural Product Database Acquisition

The LOTUS natural product database was selected as the primary chemical library.

**Database:** LOTUS_2021_03

**Input formats:** SDF and TSV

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

RDKit was used to calculate:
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

The prepared protein structure was used for subsequent receptor-grid generation.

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

The resulting scores informed the selection of two parent compounds for subsequent molecular optimisation.

## 11. REINVENT4-Assisted Molecular Optimisation

REINVENT4 version 4.9.34 was used for Mol2Mol-based analogue generation from the two selected parent compounds.

A total of 1,344 analogue records were generated:
- Lead 1: 727 records.
- Lead 2: 617 records.

RDKit was used for molecular structure validation, duplicate assessment and physicochemical descriptor calculation.

The analogue filtering and selection process included:
- Molecular structure validity assessment.
- Lipinski criteria.
- TPSA filtering.
- Synthetic accessibility assessment.
- Morgan fingerprint similarity analysis.
- MaxMin diversity selection.
- PAINS screening.
- Catechol-content assessment.

Thirty diverse compounds were selected from each lead group.

Following PAINS and catechol assessment, 12 compounds were prioritised for further evaluation: nine Lead 1 analogues and three Lead 2 analogues.

## 12. Analogue Ligand Preparation and Evaluation

Selected analogues underwent 3D ligand preparation using Schrödinger LigPrep.

The prepared compounds were subsequently evaluated using Glide Extra Precision docking and Prime MM/GBSA calculations.

The resulting scores were compared with those of their corresponding parent compounds.

The comparison was used to investigate the effects of structural modifications on predicted docking performance and binding-energy estimates.

Two analogues with complementary computational profiles were prioritised for subsequent investigation:
- Lead 2 Rank 16.
- Lead 1 Rank 24.

## 13. ADMET Prediction

ADMET prediction was performed using ADMETlab 3.0 for the top five compounds from the initial screening stage.

The prediction output included physicochemical, pharmacokinetic and toxicity-related descriptors.

The original output is retained in:

`data/ADMETlab3_top5_compounds.csv`

These predictions provide computational estimates and do not establish experimentally measured pharmacokinetic or toxicological properties.

## 14. Reproducibility and Limitations

The project uses Python scripts and documented computational procedures to support reproducibility.

Large raw chemical databases, intermediate ligand files and proprietary Schrödinger output files are maintained separately from the public GitHub repository.

Docking scores, MM/GBSA estimates and ADMET predictions are computational results. They do not independently establish biological activity, functional TEAD1 inhibition or anticancer efficacy.

Molecular dynamics simulations and subsequent trajectory analyses remain planned future work.

# Computational Workflow

## 1. Overview

This project employs an integrated structure-based computational drug discovery workflow to identify and optimise natural product-derived compounds targeting the TEAD1 palmitoylation pocket.

The workflow combines molecular informatics, ligand preparation, pharmacophore screening, molecular docking, MM/GBSA binding-energy estimation, ADMET prediction and REINVENT4-assisted molecular optimisation.

## 2. Natural Product Database Acquisition

The LOTUS natural product database was selected as the primary chemical library.

**Database:** LOTUS_2021_03

**Input formats:** SDF and TSV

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

RDKit was used to calculate:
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

The prepared protein structure was used for subsequent receptor-grid generation.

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

The resulting scores informed the selection of two parent compounds for subsequent molecular optimisation.

## 11. REINVENT4-Assisted Molecular Optimisation

REINVENT4 version 4.9.34 was used for Mol2Mol-based analogue generation from the two selected parent compounds.

A total of 1,344 analogue records were generated:
- Lead 1: 727 records.
- Lead 2: 617 records.

RDKit was used for molecular structure validation, duplicate assessment and physicochemical descriptor calculation.

The analogue filtering and selection process included:
- Molecular structure validity assessment.
- Lipinski criteria.
- TPSA filtering.
- Synthetic accessibility assessment.
- Morgan fingerprint similarity analysis.
- MaxMin diversity selection.
- PAINS screening.
- Catechol-content assessment.

Thirty diverse compounds were selected from each lead group.

Following PAINS and catechol assessment, 12 compounds were prioritised for further evaluation: nine Lead 1 analogues and three Lead 2 analogues.

## 12. Analogue Ligand Preparation and Evaluation

Selected analogues underwent 3D ligand preparation using Schrödinger LigPrep.

The prepared compounds were subsequently evaluated using Glide Extra Precision docking and Prime MM/GBSA calculations.

The resulting scores were compared with those of their corresponding parent compounds.

The comparison was used to investigate the effects of structural modifications on predicted docking performance and binding-energy estimates.

Two analogues with complementary computational profiles were prioritised for subsequent investigation:
- Lead 2 Rank 16.
- Lead 1 Rank 24.

## 13. ADMET Prediction

ADMET prediction was performed using ADMETlab 3.0 for the top five compounds from the initial screening stage.

The prediction output included physicochemical, pharmacokinetic and toxicity-related descriptors.

The original output is retained in:

`data/ADMETlab3_top5_compounds.csv`

These predictions provide computational estimates and do not establish experimentally measured pharmacokinetic or toxicological properties.

## 14. Reproducibility and Limitations

The project uses Python scripts and documented computational procedures to support reproducibility.

Large raw chemical databases, intermediate ligand files and proprietary Schrödinger output files are maintained separately from the public GitHub repository.

Docking scores, MM/GBSA estimates and ADMET predictions are computational results. They do not independently establish biological activity, functional TEAD1 inhibition or anticancer efficacy.

Molecular dynamics simulations and subsequent trajectory analyses remain planned future work.
