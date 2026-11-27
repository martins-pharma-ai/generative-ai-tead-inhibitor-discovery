from rdkit import Chem
import os

sdf_file = os.path.join(
    "data", "raw", "LOTUS_DB_LATEST",
    "LOTUS_2021_03_simple.sdf"
)

supplier = Chem.SDMolSupplier(
    sdf_file,
    removeHs=False,
    sanitize=True
)

total = 0
invalid = 0
unique_connectivity = set()
unique_stereo = set()
fragment_count = 0

print("Starting LOTUS duplicate analysis...")

for mol in supplier:
    total += 1

    if mol is None:
        invalid += 1
        continue

    fragments = Chem.GetMolFrags(mol)

    if len(fragments) > 1:
        fragment_count += 1

    mol_no_stereo = Chem.Mol(mol)
    Chem.RemoveStereochemistry(mol_no_stereo)

    smiles_no_stereo = Chem.MolToSmiles(
        mol_no_stereo,
        canonical=True,
        isomericSmiles=False
    )

    smiles_stereo = Chem.MolToSmiles(
        mol,
        canonical=True,
        isomericSmiles=True
    )

    unique_connectivity.add(smiles_no_stereo)
    unique_stereo.add(smiles_stereo)

print("\nLOTUS DUPLICATE ANALYSIS")
print("-" * 45)
print(f"Total records: {total}")
print(f"Invalid structures: {invalid}")
print(f"Unique structures ignoring stereochemistry: {len(unique_connectivity)}")
print(f"Unique structures preserving stereochemistry: {len(unique_stereo)}")
print(f"Records with disconnected fragments: {fragment_count}")

print("\nAnalysis completed.")