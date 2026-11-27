
from rdkit import Chem
from rdkit.Chem import AllChem
import os
import csv
import time

# ==========================================
# FILE SETTINGS
# ==========================================

input_file = "data/processed/LOTUS_primary_screening_library.sdf"

output_folder = "data/processed/rdkit_prepared"
report_folder = "results/rdkit_preparation_reports"

os.makedirs(output_folder, exist_ok=True)
os.makedirs(report_folder, exist_ok=True)

BATCH_SIZE = 1000
RANDOM_SEED = 2026

# ==========================================
# INITIALISE
# ==========================================

supplier = Chem.SDMolSupplier(
    input_file,
    removeHs=False
)

total_records = 0
total_embedded = 0
total_optimised = 0
total_mmff_unavailable = 0
total_failed = 0
total_skipped = 0

batch = []
batch_number = 0
start_time = time.time()

print("=" * 60)
print("FULL LOTUS LIBRARY: RDKit 3D PREPARATION")
print("=" * 60)
print(f"Batch size: {BATCH_SIZE}")
print("Starting...\n")


# ==========================================
# PROCESS ONE BATCH
# ==========================================

def process_batch(molecules, batch_no):

    global total_embedded
    global total_optimised
    global total_mmff_unavailable
    global total_failed

    output_file = os.path.join(
        output_folder,
        f"LOTUS_3D_batch_{batch_no:03d}.sdf"
    )

    report_file = os.path.join(
        report_folder,
        f"batch_{batch_no:03d}.txt"
    )

    # Do not overwrite an existing completed batch
    if os.path.exists(output_file) and os.path.exists(report_file):
        print(f"Batch {batch_no}: already completed; skipping.")
        return "skipped"

    writer = Chem.SDWriter(output_file)

    embedded = 0
    optimised = 0
    mmff_unavailable = 0
    failed = 0

    for record_number, mol in molecules:

        if mol is None:
            failed += 1
            continue

        try:
            mol.RemoveAllConformers()

            # Add explicit hydrogens
            mol = Chem.AddHs(mol)

            # Generate one 3D conformer
            params = AllChem.ETKDGv3()
            params.randomSeed = RANDOM_SEED + record_number
            params.numThreads = 2

            result = AllChem.EmbedMolecule(
                mol,
                params
            )

            if result != 0:
                failed += 1
                continue

            embedded += 1

            # MMFF94s optimisation
            properties = AllChem.MMFFGetMoleculeProperties(
                mol,
                mmffVariant="MMFF94s"
            )

            if properties is not None:

                force_field = AllChem.MMFFGetMoleculeForceField(
                    mol,
                    properties
                )

                if force_field is not None:
                    force_field.Minimize(maxIts=200)
                    optimised += 1
                    mol.SetProp("MMFF94s_status", "Optimised")
                else:
                    mmff_unavailable += 1
                    mol.SetProp("MMFF94s_status", "Unavailable")

            else:
                mmff_unavailable += 1
                mol.SetProp("MMFF94s_status", "Unavailable")

            mol.SetProp("3D_preparation", "RDKit ETKDGv3")
            mol.SetProp("Conformers_generated", "1")
            mol.SetProp("Source_record", str(record_number))

            writer.write(mol)

        except Exception as error:
            failed += 1
            print(f"Record {record_number} error: {error}")

    writer.close()

    total_embedded += embedded
    total_optimised += optimised
    total_mmff_unavailable += mmff_unavailable
    total_failed += failed

    # Save batch report
    with open(report_file, "w") as report:
        report.write(f"Batch: {batch_no}\n")
        report.write(f"Input records: {len(molecules)}\n")
        report.write(f"3D embedded: {embedded}\n")
        report.write(f"MMFF94s optimised: {optimised}\n")
        report.write(f"MMFF unavailable: {mmff_unavailable}\n")
        report.write(f"Failed: {failed}\n")

    print(
        f"Batch {batch_no}: "
        f"{embedded} embedded | "
        f"{optimised} optimised | "
        f"{failed} failed"
    )

    return "completed"


# ==========================================
# READ AND PROCESS LIBRARY IN BATCHES
# ==========================================

for record_number, mol in enumerate(supplier, start=1):

    total_records += 1
    batch.append((record_number, mol))

    if len(batch) == BATCH_SIZE:

        batch_number += 1

        status = process_batch(batch, batch_number)

        if status == "skipped":
            total_skipped += 1

        batch = []

        elapsed = (time.time() - start_time) / 60

        print(
            f"Progress: {total_records:,} records | "
            f"Elapsed: {elapsed:.1f} minutes\n"
        )


# Process the final incomplete batch
if batch:

    batch_number += 1

    status = process_batch(batch, batch_number)

    if status == "skipped":
        total_skipped += 1


# ==========================================
# FINAL REPORT
# ==========================================

elapsed = (time.time() - start_time) / 60

print("\n" + "=" * 60)
print("LIBRARY PREPARATION FINISHED")
print("=" * 60)

print(f"Input records examined: {total_records:,}")
print(f"Batches encountered: {batch_number}")
print(f"Batches skipped: {total_skipped}")
print(f"Newly embedded: {total_embedded:,}")
print(f"Newly optimised: {total_optimised:,}")
print(f"MMFF unavailable: {total_mmff_unavailable:,}")
print(f"Processing failures: {total_failed:,}")
print(f"Elapsed time: {elapsed:.2f} minutes")

print(f"\nPrepared files: {output_folder}")
print(f"Batch reports: {report_folder}")

print("\nPreparation process completed.")
