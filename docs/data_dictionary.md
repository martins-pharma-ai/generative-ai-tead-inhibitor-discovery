
# Data Dictionary

## 1. Overview

This document describes the datasets generated and used in the computational discovery and optimization of natural product-derived compounds targeting the TEAD1 palmitoylation pocket.

The primary chemical database used in this project is LOTUS (LOTUS_2021_03).

The project data cover raw chemical records, curated molecular libraries, molecular descriptors, pharmacophore screening outputs, docking results, generative analogue optimisation, and ADMET predictions.

Large raw databases, molecular structure libraries, and proprietary software files are maintained locally and are not necessarily included in the public repository.

## 2. Dataset Organisation

| Directory | Description |
|---|---|
| `data/raw/` | Original downloaded chemical databases and input files |
| `data/processed/` | Curated chemical libraries and prepared molecular structures |
| `results/` | Numerical outputs, quality assessments, and computational results |
| `figures/` | Visual representations of molecular structures, properties, and analysis results |

## 3. LOTUS Chemical Library

The initial LOTUS database contained 276,518 chemical records.

Following structural deduplication based on canonical isomeric SMILES:

- Unique structures without stereochemical distinction: 137,743
- Unique stereochemical structures: 137,746

A physicochemical filtering procedure was subsequently applied.

### Filtering criteria

| Descriptor | Selection criterion |
|---|---|
| Molecular weight (MW) | < 600 Da |
| LogP | ≤ 5 |
| Hydrogen bond donors (HBD) | ≤ 5 |
| Hydrogen bond acceptors (HBA) | ≤ 10 |
| Rotatable bonds | ≤ 10 |
| Topological polar surface area (TPSA) | ≤ 150 Å² |

The resulting primary screening library contained 70,250 compounds.

## 4. Molecular Descriptor Definitions

| Descriptor | Meaning |
|---|---|
| MW | Molecular weight, expressed in Daltons |
| LogP | Predicted octanol/water partition coefficient |
| TPSA | Topological polar surface area |
| HBD | Number of hydrogen bond donor groups |
| HBA | Number of hydrogen bond acceptor groups |
| Rotatable bonds | Number of rotatable single bonds |
| Heavy atoms | Number of non-hydrogen atoms |

These descriptors were calculated using RDKit.

## 5. Molecular Structure Preparation

Three-dimensional structures were generated using RDKit.

The preparation workflow involved:

1. Molecular structure parsing.
2. Hydrogen addition.
3. Three-dimensional coordinate generation.
4. MMFF94s energy minimisation where parameters were available.
5. Export of prepared structures into SDF batches.

Preparation statistics:

- Successfully embedded structures: 70,231
- Structures successfully minimised using MMFF94s: 70,208
- Structures without available MMFF94s parameters: 23
- Failed embedding or preparation records: 19

## 6. Important Output Files

### Processed data

| File | Description |
|---|---|
| `LOTUS_unique_molecular_descriptors.csv` | Molecular descriptors for the unique LOTUS structures |
| `LOTUS_primary_screening_library.csv` | Compounds retained after physicochemical filtering |
| `LOTUS_primary_screening_library.sdf` | Structure file containing the filtered screening library |

### Results

| File | Description |
|---|---|
| `LOTUS_descriptor_percentiles.csv` | Descriptor distribution statistics and percentile information |
| `LOTUS_flagged_compounds.csv` | Compounds flagged during initial chemical quality assessment |
| `LOTUS_quality_assessment_report.txt` | Summary of chemical library quality assessment |
| `RDKit_preparation_summary.txt` | Summary of three-dimensional structure preparation |
| `RDKit_preparation_batch_summary.csv` | Batch-level structure preparation statistics |
| `ADMETlab3_top5_compounds.csv` | ADMETlab 3.0 prediction results for five prioritised compounds |

The filenames above describe the project outputs; not every locally generated intermediate file is included in the public repository.

## 7. Pharmacophore Screening and Docking

A structure-based pharmacophore hypothesis was developed using the TEAD1 structure (PDB ID: 9FZA) and its co-crystallised ligand.

The curated library was screened against the pharmacophore hypothesis.

Key screening statistics:

- Compounds screened: 70,231
- Pharmacophore hits: 154
- Hit rate: approximately 0.219%
- LigPrep structures generated from the hits: 416

The 416 prepared structures were subsequently evaluated using Glide HTVS, SP, and XP docking workflows.

Multiple prepared structures could originate from the same LOTUS parent compound. Therefore, the best-scoring representative was retained for each unique LOTUS identifier during compound-level prioritisation.

## 8. Generative Analogue Optimization

REINVENT4 (version 4.9.34) was used for Mol2Mol-based analogue generation using two prioritised natural product parent compounds.

Generation statistics:

| Parent compound | Generated records | Passed overall physicochemical filters |
|---|---:|---:|
| Lead1: LOTUS 10485 | 727 | 267 |
| Lead2: LOTUS 12715 | 617 | 326 |
| **Total** | **1,344** | **593** |

Thirty analogues per parent compound were selected for further prioritisation. Following chemical quality assessment, including PAINS filtering and catechol-related structural review, 12 analogues were retained as a priority set.

Selected analogues were evaluated using Glide XP docking and MM/GBSA calculations.

These values represent computational scoring estimates and should not be interpreted as experimentally measured binding affinities.

## 9. ADMET Data

ADMET predictions were generated using ADMETlab 3.0 for five prioritised compounds.

The resulting dataset is stored as:

`data/ADMETlab3_top5_compounds.csv`

The file contains predicted absorption, distribution, metabolism, excretion, and toxicity-related properties.

These predictions are intended for computational prioritisation and do not replace experimental pharmacokinetic or toxicological evaluation.

## 10. Identifier Interpretation

**LOTUS ID:** Identifier assigned to a compound in the LOTUS database.

**Canonical isomeric SMILES:** Standardised text representation of a molecular structure, retaining stereochemical information.

**SDF record:** A molecular structure entry in a Structure Data File.

**Parent compound:** The original chemical entity represented by its LOTUS identifier.

**Prepared structure:** A computationally prepared molecular representation, potentially reflecting a particular protonation or tautomeric state.

**Analogue:** A generated molecular structure derived from a parent compound through the REINVENT4 optimisation workflow.

**PAINS:** Pan-assay interference compounds; structural alerts used to identify substructures that may produce assay-interfering behaviour.

**MM/GBSA:** Molecular mechanics/generalised Born surface area method used to estimate relative binding energetics computationally.

## 11. Interpretation and Limitations

The physicochemical filters were used to reduce the chemical library to a manageable size for virtual screening. They may exclude some biologically interesting natural products with properties outside the selected thresholds.

The number of prepared structures may exceed the number of parent compounds because of differences in protonation and tautomeric states.

Generative analogue selection, docking scores, MM/GBSA estimates, and ADMET predictions are computational tools for prioritisation. They do not independently establish experimental binding affinity, TEAD1 functional inhibition, pharmacological safety, or anticancer activity.

Molecular dynamics simulations and experimental validation remain necessary to investigate the stability and biological relevance of the prioritised candidates.

---

**Document status:** Updated to reflect completed chemical library preparation, pharmacophore screening, docking, REINVENT4 analogue generation, and ADMET prediction. Molecular dynamics simulations remain pending.
