from rdkit import Chem
import os
import glob
import math

# ==========================================
# FILE SETTINGS
# ==========================================

folder = "data/processed/rdkit_prepared"

files = sorted(
    glob.glob(os.path.join(folder, "LOTUS_3D_batch_*.sdf"))
)

# ==========================================
# INITIALISE COUNTERS
# ==========================================

total_records = 0
valid_records = 0
records_with_3d = 0
missing_lotus_id = 0
missing_source_record = 0
mmff_optimised = 0
mmff_unavailable = 0
invalid_coordinates = 0

source_records = set()

# ==========================================
# PROCESS ALL SDF FILES
# ==========================================

print("=" * 60)
print("PREPARED LOTUS LIBRARY QUALITY CONTROL")
print("=" * 60)

print(f"Batch files found: {len(files)}")

for file in files:

    supplier = Chem.SDMolSupplier(
        file,
        removeHs=False
    )

    for mol in supplier:

        total_records += 1

        if mol is None:
            continue

        valid_records += 1

        # Check LOTUS identifier
        if not mol.HasProp("LOTUS_IDs"):
            missing_lotus_id += 1

        # Check original record number
        if mol.HasProp("Source_record"):
            source_records.add(
                mol.GetProp("Source_record")
            )
        else:
            missing_source_record += 1

        # Check MMFF status
        if mol.HasProp("MMFF94s_status"):

            status = mol.GetProp("MMFF94s_status")

            if status == "Optimised":
                mmff_optimised += 1

            elif status == "Unavailable":
                mmff_unavailable += 1

        # Check 3D coordinates
        if mol.GetNumConformers() > 0:

            conformer = mol.GetConformer()

            if conformer.Is3D():

                positions = conformer.GetPositions()

                coordinates_valid = all(
                    math.isfinite(float(value))
                    for row in positions
                    for value in row
                )

                if coordinates_valid:
                    records_with_3d += 1
                else:
                    invalid_coordinates += 1

# ==========================================
# FINAL REPORT
# ==========================================

print("\nQUALITY CONTROL RESULTS")
print("-" * 60)

print(f"SDF files: {len(files)}")
print(f"Total SDF records: {total_records:,}")
print(f"Valid molecules: {valid_records:,}")
print(f"Valid 3D structures: {records_with_3d:,}")

print(f"MMFF94s optimised: {mmff_optimised:,}")
print(f"MMFF unavailable: {mmff_unavailable:,}")

print(f"Missing LOTUS IDs: {missing_lotus_id}")
print(f"Missing source records: {missing_source_record}")
print(f"Invalid coordinates: {invalid_coordinates}")

print(f"Unique source records: {len(source_records):,}")

print("\nFINAL ASSESSMENT")
print("-" * 60)

if (
    len(files) == 71
    and total_records == 70231
    and valid_records == 70231
    and records_with_3d == 70231
    and len(source_records) == 70231
    and missing_lotus_id == 0
    and missing_source_record == 0
    and invalid_coordinates == 0
):

    print("PASS: Prepared library passed the structural QC checks.")

else:

    print("REVIEW REQUIRED: One or more QC checks need attention.")

print("\nQuality control completed.")