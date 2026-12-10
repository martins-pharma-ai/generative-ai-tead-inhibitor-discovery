
# Project Overview

## Project Title

**Structure-Based Discovery and REINVENT4-Assisted Optimisation of Natural Product-Derived Inhibitors Targeting the TEAD1 Palmitoylation Pocket for Potential Application in Mesothelioma**

## 1. Background

TEAD1 (Transcriptional Enhanced Associate Domain-containing protein 1) is a member of the TEAD family of transcription factors involved in the Hippo signalling pathway.

Dysregulation of Hippo pathway signalling and YAP/TAZ–TEAD interactions has been implicated in several cancers, including malignant mesothelioma.

The TEAD1 palmitoylation pocket represents an attractive target for small-molecule inhibitor discovery.

Natural products provide structurally diverse chemical scaffolds that may serve as starting points for identifying novel TEAD1-binding compounds.

## 2. Research Aim

To identify and computationally optimise potential natural product-derived compounds targeting the TEAD1 palmitoylation pocket through structure-based virtual screening and generative artificial intelligence.

## 3. Research Objectives

1. Obtain and curate a natural product chemical library.
2. Evaluate the physicochemical properties and drug-likeness of the compounds.
3. Prepare three-dimensional ligand structures for computational screening.
4. Develop and apply a structure-based pharmacophore model.
5. Perform molecular docking against the TEAD1 palmitoylation pocket.
6. Evaluate selected protein–ligand complexes using molecular mechanics-based binding free-energy estimation.
7. Investigate ligand–protein interactions and predicted ADMET properties.
8. Optimise selected parent compounds using REINVENT4.
9. Evaluate generated analogues using computational drug discovery methods.
10. Investigate the stability of selected protein–ligand complexes through molecular dynamics simulations.

## 4. Target Selection

- **Target:** Human TEAD1.
- **Binding site:** TEAD1 palmitoylation/lipid-binding pocket.
- **Protein structure:** PDB ID 9FZA.
- **Structural reference ligand:** A1IHH.
- **Disease context:** Malignant pleural mesothelioma.

## 5. Computational Strategy

The project follows an integrated computational drug discovery workflow:

1. Natural product database acquisition using LOTUS.
2. Molecular structure inspection and curation.
3. Molecular descriptor calculation using RDKit.
4. Physicochemical property filtering.
5. Three-dimensional ligand preparation.
6. Structure-based pharmacophore screening using Phase.
7. Molecular docking using Glide HTVS, SP and XP.
8. Protein–ligand interaction analysis.
9. MM/GBSA binding free-energy estimation.
10. ADMET prediction using ADMETlab 3.0.
11. Generative AI-assisted molecular optimisation using REINVENT4.
12. Further computational validation, including planned molecular dynamics simulations.

## 6. Software and Computational Tools

The project utilises:

- **RDKit:** Molecular informatics, chemical curation and ligand preparation.
- **Schrödinger Maestro:** Protein preparation, pharmacophore modelling and molecular docking workflows.
- **Glide:** Molecular docking.
- **Phase:** Pharmacophore modelling and screening.
- **REINVENT4:** Generative molecular design and optimisation.
- **ADMETlab 3.0:** Prediction of absorption, distribution, metabolism, excretion and toxicity-related properties.
- **Python:** Data processing, analysis and visualisation.

## 7. Current Progress and Key Results

### 7.1 Natural Product Library Preparation

The initial LOTUS database contained 276,518 chemical records.

Following structural curation, duplicate analysis and physicochemical filtering, 70,250 compounds were retained for primary screening.

Three-dimensional preparation using RDKit produced:

- Successfully embedded structures: 70,231.
- Successfully MMFF94s-optimised structures: 70,208.
- Structures without available MMFF94s parameters: 23.
- Failed preparation records: 19.

### 7.2 Pharmacophore Screening and Molecular Docking

The curated library was screened against a structure-based pharmacophore model developed using TEAD1 (PDB ID: 9FZA).

The screening produced 154 pharmacophore hits, which were subsequently prepared using LigPrep, generating 416 structures.

These structures underwent Glide HTVS, SP and XP docking, followed by MM/GBSA evaluation of prioritised candidates.

### 7.3 Generative Analogue Optimisation

REINVENT4 version 4.9.34 was used for Mol2Mol-based analogue generation using two prioritised LOTUS parent compounds:

- LOTUS 10485.
- LOTUS 12715.

A total of 1,344 analogue records were generated, comprising 727 records for LOTUS 10485 and 617 for LOTUS 12715.

Following physicochemical filtering, 593 records passed the overall selection criteria. Thirty analogues per parent compound were selected for further evaluation.

Chemical quality assessment, including PAINS filtering and catechol-related structural review, resulted in a priority set of 12 analogues.

Selected analogues underwent further Glide XP docking and MM/GBSA evaluation.

### 7.4 ADMET Prediction

ADMET predictions were completed using ADMETlab 3.0 for five prioritised compounds.

The resulting dataset is available in:

`data/ADMETlab3_top5_compounds.csv`

These predictions provide preliminary computational information for comparing the compounds' drug-related properties.

## 8. Ongoing Work and Future Directions

Molecular dynamics simulations remain a planned stage of the project.

Selected protein–ligand complexes will undergo further investigation to assess interaction stability and protein–ligand behaviour over time when adequate computational resources become available.

Experimental validation will ultimately be required to establish the biological relevance of promising candidates.

## 9. Scientific Scope and Limitations

This project is computational in nature.

Pharmacophore screening, molecular docking, MM/GBSA calculations, generative molecular design and ADMET predictions provide computational evidence for candidate prioritisation. They do not independently establish experimental binding affinity, TEAD1 functional inhibition, pharmacological safety or anticancer efficacy.

The generated analogues are computationally designed candidates and require further validation.

Molecular dynamics simulations and appropriate experimental studies will be important for investigating the stability, biological activity and therapeutic potential of the prioritised compounds.
