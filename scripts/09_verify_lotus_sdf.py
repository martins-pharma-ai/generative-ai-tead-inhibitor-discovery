
from rdkit import Chem
import pandas as pd
import os

csv_file = "data/processed/LOTUS_primary_screening_library.csv"
sdf_file = "data/processed/LOTUS_primary_screening_library.sdf"

print("LOTUS SDF QUALITY CONTROL")
print("=" * 50)

# Check that both files exist
if not os.path.exists(csv_file):
    raise FileNotFoundError(csv_file)

if not os.path.exists(sdf_file):
    raise FileNotFoundError(sdf_file)

# Count the compounds in the original CSV
df = pd.read_csv(csv_file)
expected_count = len(df)

# Read and count the SDF records
supplier = Chem.SDMolSupplier(sdf_file, removeHs=False)

total_records = 0
valid_records = 0
missing_ids = 0

first_molecule = None

for mol in supplier:
    total_records += 1

    if mol is not None:
        valid_records += 1

        if first_molecule is None:
            first_molecule = mol

        if not mol.HasProp("LOTUS_IDs"):
            missing_ids += 1

print("\nVERIFICATION RESULTS")
print("-" * 50)
print(f"CSV compounds: {expected_count}")
print(f"SDF records: {total_records}")
print(f"Valid SDF structures: {valid_records}")
print(f"Records missing LOTUS IDs: {missing_ids}")

print("\nFILE SIZE")
print(f"SDF size: {os.path.getsize(sdf_file) / (1024**2):.2f} MB")

if first_molecule is not None:
    print("\nFIRST COMPOUND")
    print("SMILES:", Chem.MolToSmiles(first_molecule))
    print("LOTUS ID:", first_molecule.GetProp("LOTUS_IDs")
          if first_molecule.HasProp("LOTUS_IDs") else "Missing")

print("\nFINAL CHECK")
if (expected_count == total_records
        and total_records == valid_records
        and missing_ids == 0):
    print("PASS: SDF export passed the basic integrity checks.")
else:
    print("CHECK REQUIRED: One or more integrity checks failed.")
