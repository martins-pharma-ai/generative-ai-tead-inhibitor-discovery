
# Structure-Based Discovery and REINVENT4-Assisted Optimisation of Natural Product-Derived TEAD1 Inhibitors

**Project status:** Pre-MD computational screening, analogue optimisation and preliminary ADMET evaluation completed. Molecular dynamics simulations remain pending.

## Project Overview

This project investigates natural-product-derived compounds targeting the palmitoylation-binding pocket of human Transcriptional Enhanced Associate Domain 1 (TEAD1), with malignant mesothelioma as the disease context.

The workflow integrates natural-product database curation, structure-based pharmacophore screening, molecular docking, MM/GBSA calculations, ADMET prediction and REINVENT4-assisted molecular optimisation.

The objective is to identify and computationally prioritise promising molecular scaffolds for further investigation as potential TEAD1 inhibitors.

**Target:** Human TEAD1  
**Structural template:** PDB 9FZA  
**Binding strategy:** TEAD1 palmitoylation-binding pocket  
**Natural-product source:** LOTUS  
**Generative AI platform:** REINVENT4 (Mol2Mol)

## Computational Workflow

1. LOTUS natural-product library acquisition and curation.
2. Duplicate analysis and physicochemical filtering.
3. Molecular descriptor calculation and chemical-space analysis.
4. RDKit-based molecular preparation.
5. TEAD1 structure preparation and receptor-grid generation.
6. Structure-based pharmacophore development and screening.
7. LigPrep ligand preparation.
8. Glide HTVS, SP and XP molecular docking.
9. MM/GBSA binding-energy estimation.
10. Selection of two parent compounds for analogue generation.
11. REINVENT4 Mol2Mol analogue generation.
12. Physicochemical, structural-diversity and synthetic-accessibility filtering.
13. PAINS screening and catechol-content assessment.
14. Glide XP docking and MM/GBSA evaluation of selected analogues.
15. ADMETlab 3.0 prediction for the top five initial compounds.
16. Preliminary medicinal-chemistry and structure–activity relationship analysis.
17. Molecular dynamics simulations (planned).

## Initial Natural-Product Screening

The initial screening workflow involved the LOTUS natural-product database and the TEAD1 palmitoylation-binding pocket.

| Screening parameter | Result |
|---|---:|
| Initial LOTUS dataset | 276,518 |
| Compounds retained after physicochemical filtering | 70,250 |
| Successfully prepared 3D structures | 70,231 |
| Full-library pharmacophore hits | 154 |
| LigPrep-generated structures | 416 |

Two parent compounds were prioritised for subsequent analogue generation.

## REINVENT4 Analogue Generation and Optimisation

REINVENT4 Mol2Mol was used to generate analogues from the two selected parent compounds.

A total of **1,344 analogue records** were generated.

| Metric | Lead 1 | Lead 2 |
|---|---:|---:|
| Generated records | 727 | 617 |
| Valid structures | 727 | 617 |
| Unique valid structures | 727 | 617 |
| Lipinski filter pass | 438 | 480 |
| TPSA below 140 Å² | 452 | 421 |
| SA Score below 5 | 727 | 617 |
| Overall physicochemical filter pass | 267 | 326 |
| Diverse compounds selected | 30 | 30 |
| PAINS-negative among selected 30 | 9 | 3 |
| PAINS-negative and catechol-free priority set | 9 | 3 |

The final priority set consisted of **12 compounds: nine Lead 1 analogues and three Lead 2 analogues**.

The selected compounds underwent 3D ligand preparation, Glide XP docking and MM/GBSA evaluation.

## Parent–Analogue Docking and MM/GBSA Results

| Compound | Type | Glide XP | MM/GBSA |
|---|---|---:|---:|
| Lead 1 parent | Parent | -14.525 | -68.14 |
| Lead 1 Rank 2 | Analogue | -14.261 | -68.14 |
| Lead 1 Rank 24 | Analogue | -12.877 | -81.40 |
| Lead 2 parent | Parent | -13.899 | -62.87 |
| Lead 2 Rank 16 | Analogue | -15.677 | -54.75 |
| Lead 2 Rank 22 | Analogue | -12.901 | -66.53 |

More negative values are more favourable within each scoring method. Glide XP and MM/GBSA are different computational metrics and should not be interpreted interchangeably.

### Priority Analogues

- **Lead 2 Rank 16:** Strongest Glide XP score (-15.677), but a less favourable MM/GBSA estimate than its parent.
- **Lead 1 Rank 24:** Most favourable MM/GBSA estimate (-81.40), but a less favourable Glide XP score than its parent.
- **Lead 1 Rank 2:** Similar MM/GBSA estimate to its parent.
- **Lead 2 Rank 22:** Less favourable in both reported scoring methods relative to its parent.

Lead 2 Rank 16 and Lead 1 Rank 24 were prioritised for further investigation because of their complementary computational profiles.

No single analogue is considered a confirmed best binder based on these calculations alone.

## ADMET Evaluation

ADMET prediction was performed using **ADMETlab 3.0** for the top five initial compounds.

The original prediction output is available in:

`data/ADMETlab3_top5_compounds.csv`

The dataset contains predicted physicochemical, pharmacokinetic and toxicity-related descriptors.

These predictions are computational estimates and require experimental validation.


## Medicinal-Chemistry Interpretation of Parent–Analogue Optimisation

The REINVENT4-assisted optimisation explored modifications to specific structural regions of the two parent compounds. The modifications involved changes in aromatic substitution patterns, hydroxylation, methoxy substitution, side-chain composition and, in some cases, the molecular scaffold itself.

### Lead 1: Parent-to-Analogue Modifications

**Lead 1 Rank 2**

The principal modification involved changing the catechol-containing aromatic region of the parent compound to a monophenolic arrangement. This reduced the number of hydroxyl substituents on that aromatic region while retaining the broader fused heterocyclic scaffold and much of the original molecular framework.

The analogue retained a methoxy/hydroxyl-substituted aromatic arrangement elsewhere in the molecule. Its Glide XP score (-14.261) was slightly less favourable than that of the parent (-14.525), while both compounds had the same reported MM/GBSA value (-68.14).

**Lead 1 Rank 24**

This analogue underwent more substantial structural modification. Compared with the parent, the acetyl substituent was removed, accompanied by changes in the fused heterocyclic scaffold connectivity and aromatic substitution pattern.

The resulting structure retained a methoxy/hydroxyl-substituted aromatic region but displayed a different overall arrangement of the molecular framework and substituents.

Although its Glide XP score (-12.877) was less favourable than that of the parent (-14.525), its MM/GBSA estimate (-81.40) was more favourable than the parent value (-68.14).

### Lead 2: Parent-to-Analogue Modifications

**Lead 2 Rank 16**

The optimisation involved substantial modification of the aromatic substitution pattern. The catechol-rich aromatic region of the parent was replaced by a dimethyl-substituted phenyl group.

The other aromatic region was modified to incorporate a phenolic ring bearing a hydroxy-rich side chain. This introduced additional hydroxyl functionality and changed the distribution of polar groups across the molecule.

The analogue produced the strongest Glide XP score among the reported parent–analogue comparisons (-15.677 versus -13.899 for the parent). However, its MM/GBSA estimate (-54.75) was less favourable than the parent value (-62.87).

**Lead 2 Rank 22**

This analogue displayed a different aromatic substitution pattern, incorporating methoxy and hydroxyl substituents together with a nitro-substituted aromatic region.

The introduction of the nitro group represents an important structural change and a medicinal-chemistry liability that warrants further assessment. The analogue also showed changes in the aromatic substitution and linker arrangement relative to the parent.

Its Glide XP score (-12.901) and MM/GBSA estimate (-66.53) were both less favourable than the corresponding parent values (-13.899 and -62.87, respectively).

### Overall Structure–Activity Relationship Observations

The optimisation produced different structural outcomes across the two parent scaffolds.

- Lead 1 Rank 2 explored catechol-to-monophenol modification while largely retaining the parent molecular framework.
- Lead 1 Rank 24 involved acetyl removal and more substantial changes to scaffold connectivity and substituent arrangement.
- Lead 2 Rank 16 explored replacement of a catechol-rich aromatic region with a dimethylphenyl group and introduction of a hydroxy-rich side chain.
- Lead 2 Rank 22 explored methoxy/hydroxyl and nitro substitution on the aromatic regions.

These structural modifications were associated with different Glide XP and MM/GBSA profiles. The findings suggest that the effects of analogue optimisation were dependent on both the molecular scaffold and the specific region modified.

The docking and MM/GBSA results are computational estimates. They do not establish experimentally measured structure–activity relationships or confirm improved biological activity.
les.

PAINS alerts were used as screening flags. They do not independently establish that a compound is inactive, toxic or unsuitable for further investigation.

## Current Research Status

| Research stage | Status |
|---|---|
| LOTUS database acquisition and curation | Completed |
| Molecular descriptor calculation | Completed |
| Physicochemical filtering | Completed |
| RDKit molecular preparation | Completed |
| TEAD1 protein preparation | Completed |
| Receptor-grid generation | Completed |
| Pharmacophore development and screening | Completed |
| LigPrep preparation | Completed |
| Glide HTVS/SP/XP docking | Completed |
| MM/GBSA calculations | Completed |
| REINVENT4 analogue generation | Completed |
| Analogue filtering and diversity selection | Completed |
| PAINS and catechol assessment | Completed |
| Analogue docking and MM/GBSA | Completed |
| Top-five ADMETlab 3.0 evaluation | Completed |
| Molecular dynamics simulations | Pending |
| Further trajectory and interaction analysis | Pending |

## Next Research Phase

The next planned phase is molecular dynamics simulation of the two prioritised protein–ligand complexes:

1. Lead 2 Rank 16.
2. Lead 1 Rank 24.

Where computational resources permit, subsequent analyses will include RMSD, RMSF, radius of gyration, hydrogen-bond occupancy and ligand–protein interaction stability.

These analyses will help assess the stability of the predicted complexes and support further lead prioritisation.

## Limitations

- Docking scores and MM/GBSA values are computational estimates, not experimentally measured binding affinities.
- The different scoring profiles of the prioritised analogues require further investigation.
- ADMETlab predictions do not establish actual pharmacokinetic or toxicological behaviour.
- PAINS alerts are screening indicators, not proof of toxicity or inactivity.
- Molecular dynamics simulations have not yet been performed.
- Predicted binding does not establish inhibition of TEAD1 palmitoylation, YAP/TAZ signalling or anticancer efficacy.
- Experimental biochemical and cellular validation will be required.

## Software and Computational Tools

- Schrödinger Maestro
- Glide
- Phase
- LigPrep
- Prime MM/GBSA
- RDKit
- Python
- REINVENT4
- ADMETlab 3.0

## Repository Organisation

- `data/` – Input data and ADMET prediction results.
- `docs/` – Project documentation, computational workflow and SAR interpretation.
- `results/` – Docking and MM/GBSA results.
- `figures/` – Directory reserved for research figures and visualisations.
- `scripts/` – Python scripts for data processing and analysis.
- `notebooks/` – Computational analysis notebooks.

## Researcher

Martins Detu Ikpechukwu

Computational Drug Discovery | Medicinal Chemistry | Natural Products | AI-Assisted Drug Design
