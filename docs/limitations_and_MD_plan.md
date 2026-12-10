# Project status, limitations and planned MD phase

## Current status

The analogue-generation, cheminformatics triage, LigPrep, Glide XP docking, MM-GBSA calculations and preliminary interaction-diagram review are complete for the selected compounds.

**Molecular dynamics simulations have not yet been performed.** This repository therefore documents a pre-MD computational screening milestone, not a completed validation of TEAD1 inhibition.

## Priority complexes for MD

1. TEAD1–Lead 2 Rank 16: prioritised because of its Glide XP score (-15.677) and improvement relative to the Lead 2 parent (-13.899).
2. TEAD1–Lead 1 Rank 24: prioritised because of its MM-GBSA value (-81.40) relative to the Lead 1 parent (-68.14).

These are complementary candidates. The discrepancy between XP and MM-GBSA should be examined rather than ignored.

## Suggested MD analyses

After simulations are completed, report methods and results transparently, including:
- Simulation length, force field, water model, ions, temperature, pressure and equilibration protocol.
- Protein backbone and ligand RMSD.
- Per-residue RMSF.
- Radius of gyration.
- Hydrogen-bond occupancy and contact persistence.
- Ligand–protein contact analysis.
- Trajectory stability and any ligand displacement.
- Replicate simulations, if feasible.
- MM-GBSA on appropriately selected trajectory frames, with protocol and uncertainty clearly stated.

Use the same preparation and analysis protocol for parent and analogue complexes if making comparative claims.

## Scientific limitations

Computational docking and MM-GBSA do not establish experimental binding affinity. A predicted pose in the TEAD1 palmitoylation pocket does not demonstrate inhibition of TEAD1 palmitoylation, disruption of YAP/TAZ signalling or anticancer activity. PAINS-negative status does not prove safety. Catechol removal does not prove reduced toxicity. Experimental biochemical and cellular assays are required to validate the hypotheses.
