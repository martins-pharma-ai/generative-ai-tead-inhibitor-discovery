
from rdkit import Chem
from rdkit.Chem import AllChem
import os
import time

# --------------------------------------------------
# FILE SETTINGS
# --------------------------------------------------

input_file = "data/processed/LOTUS_primary_screening_library.sdf"

output_folder = "data/processed/rdkit_prepared"
output_file = os.path.join(
    output_folder,
    "LOTUS_3D_pilot_500.sdf"
)

os.makedirs(output_folder, exist_ok=True)

# Pilot size: first 500 records
PILOT_SIZE = 500

# Reproducible conformer generation
RANDOM_SEED = 2026

# --------------------------------------------------
# INITIALISE
# --------------------------------------------------

supplier = Chem.SDMolSupplier(
    input_file,
    removeHs=False
)

writer = Chem.SDWriter(output_file)

total = 0
embedded = 0
optimised = 0
mmff_unavailable = 0
embedding_failed = 0

start_time = time.time()

print("RDKit 3D PREPARATION PILOT")
print("=" * 55)
print(f"Input: {input_file}")
print(f"Pilot size: {PILOT_SIZE}")
print("\nStarting preparation...\n")

# --------------------------------------------------
# PROCESS MOLECULES
# --------------------------------------------------

for mol in supplier:

    if total >= PILOT_SIZE:
        break

    total += 1

    if mol is None:
        embedding_failed += 1
        continue

    try:
        # Remove any existing conformers
        mol.RemoveAllConformers()

        # Add explicit hydrogens
        mol = Chem.AddHs(mol)

        # Generate one 3D conformer
        params = AllChem.ETKDGv3()
        params.randomSeed = RANDOM_SEED + total
        params.numThreads = 2

        result = AllChem.EmbedMolecule(
            mol,
            params
        )

        if result != 0:
            embedding_failed += 1
            continue

        embedded += 1

        # Attempt MMFF94s optimisation
        mmff_properties = AllChem.MMFFGetMoleculeProperties(
            mol,
            mmffVariant="MMFF94s"
        )

        if mmff_properties is not None:

            force_field = AllChem.MMFFGetMoleculeForceField(
                mol,
                mmff_properties
            )

            if force_field is not None:
                force_field.Minimize(maxIts=200)
                optimised += 1
                mol.SetProp("MMFF94s_status", "Optimised")

            else:
                mmff_unavailable += 1
                mol.SetProp("MMFF94s_status", "Force field unavailable")

        else:
            mmff_unavailable += 1
            mol.SetProp("MMFF94s_status", "Parameters unavailable")

        # Record preparation information
        mol.SetProp("3D_preparation", "RDKit ETKDGv3")
        mol.SetProp("Conformers_generated", "1")

        writer.write(mol)

    except Exception as error:
        embedding_failed += 1
        print(f"Record {total} failed: {error}")

    if total % 100 == 0:
        print(f"Processed {total}/{PILOT_SIZE}")

# --------------------------------------------------
# CLOSE AND REPORT
# --------------------------------------------------

writer.close()

elapsed = time.time() - start_time

print("\n" + "=" * 55)
print("PILOT PREPARATION RESULTS")
print("=" * 55)

print(f"Input records examined: {total}")
print(f"Successful 3D embeddings: {embedded}")
print(f"MMFF94s optimised: {optimised}")
print(f"MMFF parameters unavailable: {mmff_unavailable}")
print(f"Embedding/processing failures: {embedding_failed}")

print(f"\nTime taken: {elapsed / 60:.2f} minutes")
print(f"Output file: {output_file}")

if total > 0:
    print(f"3D embedding success: {embedded / total * 100:.2f}%")

print("\nPilot preparation completed.")
