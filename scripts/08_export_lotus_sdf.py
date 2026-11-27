
from rdkit import Chem
import pandas as pd
import os

input_file = "data/processed/LOTUS_primary_screening_library.csv"

output_file = "data/processed/LOTUS_primary_screening_library.sdf"

print("Loading curated LOTUS library...")

df = pd.read_csv(input_file)

writer = Chem.SDWriter(output_file)

successful = 0
failed = 0

for index, row in df.iterrows():

    smiles = row["SMILES"]

    mol = Chem.MolFromSmiles(smiles)

    if mol is None:
        failed += 1
        continue

    # Preserve compound identifiers
    for prop in ["LOTUS_IDs", "Names"]:
        if prop in row and pd.notna(row[prop]):
            mol.SetProp(prop, str(row[prop]))

    mol.SetProp("Original_SMILES", smiles)

    mol.SetProp(
        "Library_Record",
        str(index + 1)
    )

    writer.write(mol)
    successful += 1

writer.close()

print("\nSDF EXPORT RESULTS")
print("=" * 45)

print(f"Input compounds: {len(df)}")
print(f"Successfully exported: {successful}")
print(f"Failed structures: {failed}")

print("\nOutput file:")
print(output_file)

print("\nSDF export completed.")
