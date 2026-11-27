# Project Overview

## Project Title

**Structure-Based Discovery and REINVENT4-Assisted Optimisation of Natural Product-Derived Inhibitors Targeting the TEAD1 Palmitoylation Pocket for Potential Application in Mesothelioma**

## 1. Background

TEAD1 (Transcriptional Enhanced Associate Domain-containing protein 1) is a member of the TEAD family of transcription factors involved in the Hippo signalling pathway.

Dysregulation of Hippo pathway signalling and YAP/TAZ–TEAD interactions has been implicated in several cancers, including malignant mesothelioma.

The TEAD palmitoylation pocket represents an attractive target for small-molecule inhibitor discovery.

Natural products provide structurally diverse chemical scaffolds that may serve as starting points for identifying novel TEAD1-binding compounds.

## 2. Research Aim

To identify potential natural product-derived inhibitors targeting the TEAD1 palmitoylation pocket through structure-based virtual screening and computational optimisation using generative artificial intelligence.

## 3. Research Objectives

1. Obtain and curate a natural product chemical library.
2. Evaluate the physicochemical properties and drug-likeness of the compounds.
3. Prepare three-dimensional ligand structures for computational screening.
4. Develop and apply a structure-based pharmacophore model.
5. Perform molecular docking against the TEAD1 palmitoylation pocket.
6. Evaluate selected protein–ligand complexes using molecular mechanics-based binding free-energy estimation.
7. Investigate ligand–protein interactions and predicted ADMET properties.
8. Select promising compounds for further optimisation using REINVENT4.
9. Evaluate the generated analogues using computational drug discovery methods.
10. Investigate the stability of selected protein–ligand complexes through molecular dynamics simulations when adequate computational resources become available.

## 4. Target Selection

- **Target:** Human TEAD1.
- **Binding site:** TEAD1 palmitoylation/lipid-binding pocket.
- **Protein structure:** PDB ID 9FZA.
- **Structural reference ligand:** A1IHH.
- **Disease context:** Malignant pleural mesothelioma.

## 5. Computational Strategy

The project follows an integrated computational drug discovery workflow:

1. Natural product database acquisition.
2. Molecular structure inspection and curation.
3. Molecular descriptor calculation.
4. Physicochemical property filtering.
5. Three-dimensional ligand preparation.
6. Structure-based pharmacophore screening.
7. Molecular docking.
8. Protein–ligand interaction analysis.
9. MM/GBSA binding free-energy estimation.
10. ADMET prediction.
11. Generative AI-assisted molecular optimisation.
12. Further computational validation.

## 6. Software and Computational Tools

The project utilises:

- RDKit – Molecular informatics and ligand preparation.
- Schrödinger Maestro – Protein preparation, pharmacophore modelling and molecular docking.
- Glide – Molecular docking.
- Phase – Pharmacophore modelling and screening.
- REINVENT4 – Generative molecular design and optimisation.
- Python – Data processing, analysis and visualisation.

Additional computational tools may be incorporated as the project progresses.

## 7. Current Progress

The following preliminary activities have been completed:

- Acquisition and inspection of the LOTUS natural product database.
- Molecular structure parsing and duplicate analysis.
- Calculation of molecular descriptors.
- Physicochemical property filtering.
- Molecular descriptor distribution analysis.
- RDKit-based three-dimensional ligand preparation.
- Batch-level preparation quality assessment.
- Initial GitHub repository organisation and documentation.

The curated LOTUS library contained 70,250 compounds following the selected physicochemical filters.

Of these, 70,231 were successfully embedded in three dimensions, 70,208 were MMFF94s optimised, 23 had MMFF parameter availability limitations, and 19 were reported as failed.

## 8. Future Directions

The next stages involve pharmacophore screening, molecular docking, binding interaction analysis, MM/GBSA evaluation, ADMET prediction and REINVENT4-assisted optimisation.

Molecular dynamics simulations are planned for subsequent validation when sufficient computational resources become available.

## 9. Scientific Scope and Limitations

This project is computational in nature.

Predicted binding affinity, docking scores, molecular interactions and ADMET properties are computational estimates and do not independently establish biological activity, TEAD1 functional inhibition or anticancer efficacy.

Experimental validation will be necessary to establish the biological relevance of promising compounds.