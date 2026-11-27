
from rdkit import Chem
from rdkit.Chem import Descriptors, rdMolDescriptors
import pandas as pd
import os

# Input and output files
sdf_file = os.path.join(
    "data", "raw", "LOTUS_DB_LATEST",
    "LOTUS_2021_03_simple.sdf"
)

output_file = os.path.join(
    "data", "processed",
    "LOTUS_unique_molecular_descriptors.csv"
)

os.makedirs("data/processed", exist_ok=True)

# Read LOTUS database
supplier = Chem.SDMolSupplier(
    sdf_file,
    removeHs=False,
    sanitize=True
)

# Store unique stereochemical structures
unique_molecules = {}

print("Reading LOTUS database...")
print("Calculating molecular descriptors...")

total = 0
invalid = 0

for mol in supplier:
    total += 1

    if mol is None:
        invalid += 1
        continue

    # Generate canonical isomeric SMILES
    smiles = Chem.MolToSmiles(
        mol,
        canonical=True,
        isomericSmiles=True
    )

    if smiles not in unique_molecules:
        unique_molecules[smiles] = {
            "mol": mol,
            "lotus_ids": set(),
            "names": set()
        }

    # Preserve original database identifiers
    for prop in mol.GetPropNames():

        value = mol.GetProp(prop).strip()

        if not value:
            continue

        if "lotus" in prop.lower() and "id" in prop.lower():
            unique_molecules[smiles]["lotus_ids"].add(value)

        if prop.lower() == "name":
            unique_molecules[smiles]["names"].add(value)

# Calculate descriptors
results = []

for smiles, item in unique_molecules.items():

    mol = item["mol"]

    row = {
        "SMILES": smiles,
        "LOTUS_IDs": ";".join(sorted(item["lotus_ids"])),
        "Names": ";".join(sorted(item["names"])),

        "Molecular_Weight": Descriptors.MolWt(mol),

        "LogP": Descriptors.MolLogP(mol),

        "TPSA": rdMolDescriptors.CalcTPSA(mol),

        "HBD": rdMolDescriptors.CalcNumHBD(mol),

        "HBA": rdMolDescriptors.CalcNumHBA(mol),

        "Rotatable_Bonds":
            rdMolDescriptors.CalcNumRotatableBonds(mol),

        "Heavy_Atoms": mol.GetNumHeavyAtoms()
    }

    results.append(row)

# Save results
df = pd.DataFrame(results)

df.to_csv(output_file, index=False)

# Display summary
print("\n" + "=" * 55)
print("LOTUS MOLECULAR DESCRIPTOR ANALYSIS")
print("=" * 55)

print(f"Total original records: {total}")
print(f"Invalid structures: {invalid}")
print(f"Unique stereochemical structures: {len(df)}")

print("\nDESCRIPTOR SUMMARY")
print(df[
    [
        "Molecular_Weight",
        "LogP",
        "TPSA",
        "HBD",
        "HBA",
        "Rotatable_Bonds",
        "Heavy_Atoms"
    ]
].describe().round(2))

print("\nSaved descriptor dataset:")
print(output_file)

print("\nAnalysis completed successfully.")
