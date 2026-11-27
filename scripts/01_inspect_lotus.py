from rdkit import Chem
import os

sdf_file = os.path.join(
    "data", "raw", "LOTUS_DB_LATEST",
    "LOTUS_2021_03_simple.sdf"
)

print("=" * 60)
print("LOTUS NATURAL PRODUCT DATABASE INSPECTION")
print("=" * 60)

if not os.path.exists(sdf_file):
    raise FileNotFoundError(
        f"Could not find SDF file: {sdf_file}"
    )

print("\nSDF file found successfully.")

supplier = Chem.SDMolSupplier(
    sdf_file,
    removeHs=False,
    sanitize=True
)

total = 0
valid = 0
invalid = 0
first_molecule = None

print("\nInspecting molecular structures...")

for mol in supplier:
    total += 1

    if mol is None:
        invalid += 1
    else:
        valid += 1

        if first_molecule is None:
            first_molecule = mol

print("\nDATABASE INSPECTION RESULTS")
print("-" * 40)
print(f"Total records: {total}")
print(f"Valid structures: {valid}")
print(f"Invalid structures: {invalid}")

if total:
    print(f"Valid structures: {valid / total * 100:.2f}%")

if first_molecule:
    print("\nFIRST VALID MOLECULE")
    print(Chem.MolToSmiles(first_molecule))

    print("\nMOLECULE PROPERTIES")
    for prop in first_molecule.GetPropNames():
        print(f"{prop}: {first_molecule.GetProp(prop)}")

print("\nInspection completed.")