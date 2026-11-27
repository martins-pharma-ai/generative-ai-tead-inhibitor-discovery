# generative-ai-tead-inhibitor-discovery
# Structure-Based Discovery and Generative AI-Assisted Optimization of Natural Product-Derived TEAD1 Inhibitors

## Project Overview

This research project investigates the computational discovery and optimisation of natural product-derived compounds targeting the palmitoylation-binding pocket of Transcriptional Enhanced Associate Domain 1 (TEAD1), a key transcriptional regulator involved in the Hippo signalling pathway.
The study explores the application of structure-based virtual screening, pharmacophore modelling, molecular docking, molecular mechanics/generalized Born surface area (MM/GBSA) calculations, and generative artificial intelligence for the identification and optimisation of potential TEAD1 inhibitors.
The ultimate research objective is to identify promising natural product-derived molecular scaffolds for further investigation as potential therapeutic candidates against mesothelioma.

## Research Objectives
1. Identify natural product compounds with potential affinity for the TEAD1 palmitoylation-binding pocket.
2. Develop and apply a structure-based pharmacophore model for virtual screening.
3. Evaluate selected compounds using molecular docking and MM/GBSA calculations.
4. Investigate protein–ligand interactions and predicted pharmacokinetic properties.
5. Apply generative AI-assisted molecular optimisation to selected lead compounds.
6. Evaluate the structural and dynamic stability of prioritised protein–ligand complexes when computational resources become available.

## Computational Workflow
The project follows an integrated computational drug discovery workflow:

1. Target selection and structural preparation.
2. Natural product database acquisition and curation.
3. Molecular descriptor calculation and chemical space analysis.
4. Molecular property-based filtering.
5. Three-dimensional ligand preparation.
6. Structure-based pharmacophore development.
7. Pharmacophore-based virtual screening.
8. Ligand preparation using LigPrep.
9. Glide HTVS, SP and XP molecular docking.
10. MM/GBSA binding energy estimation.
11. Protein–ligand interaction analysis.
12. ADMET evaluation.
13. REINVENT4-assisted molecular optimisation.
14. Molecular dynamics simulations (planned).

## Target Protein

- **Target:** Transcriptional Enhanced Associate Domain 1 (TEAD1).
- **Structural template:** Protein Data Bank entry 9FZA.
- **Binding strategy:** TEAD1 palmitoylation-binding pocket.
- **Disease context:** Mesothelioma.

## Current Research Progress

| Research stage | Status |
|---|---|
| LOTUS natural product database acquisition | Completed |
| Structure inspection and duplicate analysis | Completed |
| Molecular descriptor calculation | Completed |
| Chemical space analysis | Completed |
| Molecular property filtering | Completed |
| RDKit 3D ligand preparation | Completed |
| TEAD1 protein preparation | Completed |
| Receptor grid generation | Completed |
| Pharmacophore development | Completed |
| Pilot pharmacophore screening | Completed |
| Full-library pharmacophore screening | Completed |
| LigPrep preparation | Completed |
| Glide HTVS, SP and XP docking | Completed |
| MM/GBSA calculations | Completed |
| Detailed interaction analysis | In progress |
| ADMET evaluation | Planned |
| REINVENT4 molecular optimisation | Planned |
| Molecular dynamics simulations | Planned |

### Preliminary Screening Statistics
- Initial LOTUS dataset: 276,518 records.
- Unique stereochemical structures identified: 137,746.
- Compounds retained after molecular property filtering: 70,250.
- Successfully prepared 3D structures: 70,231.
- Full-library pharmacophore hits: 154.
- LigPrep-generated structures: 416.
- molecular docking (HTVS-SP-XP)
- Unique natural product candidates selected for MM/GBSA evaluation: 10.

These figures represent computational screening results and do not establish experimental inhibitory activity.

## Software and Computational Tools

- Schrödinger Maestro
- Glide
- Phase
- LigPrep
- Prime MM/GBSA
- RDKit
- Python
- REINVENT4 (planned)

## Repository Organisation

This repository will contain:

- `data/` – Selected input and processed datasets.
- `scripts/` – Python scripts used for data processing and analysis.
- `docs/` – Research background, protocols and documentation.
- `results/` – Computational screening and analysis results.
- `figures/` – Research figures and visualisations.
- `notebooks/` – Computational analysis notebooks.


## Research Status

This project is currently undergoing computational validation and lead optimization.

Molecular dynamics simulations will be undertaken at a later stage when suitable computational resources become available.

## Note
All identified compounds are computationally prioritised candidates. Predicted binding, docking scores and calculated binding energies do not establish experimental TEAD1 inhibition, suppression of YAP/TAZ signalling or anticancer efficacy.
Experimental validation will be necessary to establish biological activity.

## Researcher

**Martins Ikpechukwu**

Computational Drug Discovery | Medicinal Chemistry | Natural Products | AI-Assisted Drug Design
