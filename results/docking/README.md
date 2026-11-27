
# Molecular Docking Results

## Overview
This directory contains the molecular docking results obtained during the structure-based virtual screening of natural product-derived compounds against the TEAD1 palmitoylation pocket.
The docking workflow was performed using Schrödinger Glide.

## Current Results
The prioritised compounds were selected following pharmacophore screening and sequential Glide HTVS, SP, and XP docking.
The top 10 unique LOTUS compounds were subsequently evaluated using molecular mechanics/generalized Born surface area (MM/GBSA) calculations.
The numerical results are provided in:
- `../Top10_LOTUS_compounds.csv`
The dataset contains:
- LOTUS compound identifiers
- Glide XP docking scores
- MM/GBSA binding energy estimates

## Planned Analysis
Further analysis will include:
- Identification of the natural product names and structures.
- Examination of protein–ligand interactions.
- Identification of key amino acid residues involved in ligand binding.
- Comparison with the co-crystallised reference ligand A1IHH.
- Selection of promising candidates for further optimisation.

## Important Note
Docking scores and MM/GBSA calculations provide computational estimates. They do not independently establish experimental binding affinity or biological activity.
