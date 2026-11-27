
import os
import pandas as pd

input_file = os.path.join(
    "data", "processed",
    "LOTUS_unique_molecular_descriptors.csv"
)

output_folder = "data/processed"
os.makedirs(output_folder, exist_ok=True)

print("Loading LOTUS descriptor dataset...")

df = pd.read_csv(input_file)

print(f"Starting compounds: {len(df)}")

# Preliminary project-specific filters
criteria = {
    "Molecular_Weight": (
        df["Molecular_Weight"].between(150, 600)
    ),
    "LogP": (
        df["LogP"].between(-2, 5)
    ),
    "TPSA": (
        df["TPSA"] <= 140
    ),
    "HBD": (
        df["HBD"] <= 5
    ),
    "HBA": (
        df["HBA"] <= 10
    ),
    "Rotatable_Bonds": (
        df["Rotatable_Bonds"] <= 10
    ),
    "Heavy_Atoms": (
        df["Heavy_Atoms"] <= 70
    )
}

# Report individual filter counts
print("\nINDIVIDUAL FILTER RESULTS")
print("=" * 50)

for name, condition in criteria.items():
    print(
        f"{name}: {condition.sum()} pass; "
        f"{(~condition).sum()} fail"
    )

# Combine all criteria
combined_filter = pd.Series(True, index=df.index)

for condition in criteria.values():
    combined_filter &= condition

# Split the dataset
primary_library = df[combined_filter].copy()
excluded_library = df[~combined_filter].copy()

# Save both datasets
primary_file = os.path.join(
    output_folder,
    "LOTUS_primary_screening_library.csv"
)

excluded_file = os.path.join(
    output_folder,
    "LOTUS_excluded_relaxed_library.csv"
)

primary_library.to_csv(primary_file, index=False)
excluded_library.to_csv(excluded_file, index=False)

# Summary
print("\nFINAL LIBRARY SUMMARY")
print("=" * 50)

print(f"Starting compounds: {len(df)}")
print(f"Primary screening library: {len(primary_library)}")
print(f"Excluded/relaxed library: {len(excluded_library)}")

percentage = (
    len(primary_library) / len(df) * 100
    if len(df) else 0
)

print(f"Percentage retained: {percentage:.2f}%")

print("\nFiles saved:")
print(primary_file)
print(excluded_file)

print("\nPrimary library filtering completed.")
