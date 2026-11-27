
# Data Dictionary

## 1. Overview

This document describes the datasets generated and used in the computational discovery of natural product-derived inhibitors targeting the TEAD1 palmitoylation pocket.

The primary chemical database used in this project is LOTUS (LOTUS_2021_03).

The datasets are organised into raw input data, processed chemical libraries, molecular descriptors, screening results, and computational analysis outputs.

## 2. Dataset Organisation

| Directory | Description |
|---|---|
| `data/raw/` | Original downloaded chemical databases and input files |
| `data/processed/` | Curated chemical libraries and prepared molecular structures |
| `results/` | Numerical outputs, quality assessments, and computational results |
| `figures/` | Visual representations of molecular properties and analysis results |

Large raw databases, molecular structure libraries, and proprietary software files are maintained locally and are not included in the public repository.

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

The final preparation produced 70,231 successfully embedded 3D structures.

A total of 70,208 structures underwent successful MMFF94s minimisation.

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

## 8. Identifier Interpretation

**LOTUS ID:** Identifier assigned to a compound in the LOTUS database.

**Canonical isomeric SMILES:** Standardised text representation of a molecular structure, retaining stereochemical information.

**SDF record:** A molecular structure entry in an Structure Data File.

**Parent compound:** The original chemical entity represented by its LOTUS identifier.

**Prepared structure:** A computationally prepared molecular representation, potentially reflecting a particular protonation or tautomeric state.

## 9. Interpretation and Limitations

The physicochemical filters were used to reduce the chemical library to a manageable size for virtual screening. They may exclude some biologically interesting natural products with properties outside the selected thresholds.

The number of prepared structures may exceed the number of parent compounds because of differences in protonation and tautomeric states.

Docking scores and molecular mechanics-based binding energy estimates are computational predictions. They do not independently establish experimental binding affinity, TEAD1 functional inhibition, or anticancer activity.

All computational findings require appropriate experimental validation.

---

**Document status:** Updated as the computational workflow progresses.
