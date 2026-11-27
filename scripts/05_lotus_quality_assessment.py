import os
import pandas as pd

# Input and output paths
input_file = os.path.join(
    "data", "processed",
    "LOTUS_unique_molecular_descriptors.csv"
)

output_folder = "results"
os.makedirs(output_folder, exist_ok=True)

# Load dataset
print("Loading LOTUS descriptor dataset...")

df = pd.read_csv(input_file)

print(f"Total compounds loaded: {len(df)}")

# Descriptor columns
descriptor_columns = [
    "Molecular_Weight",
    "LogP",
    "TPSA",
    "HBD",
    "HBA",
    "Rotatable_Bonds",
    "Heavy_Atoms"
]

# Check missing values
missing_values = df[descriptor_columns].isnull().sum()

# Calculate percentile statistics
percentiles = df[descriptor_columns].describe(
    percentiles=[0.05, 0.25, 0.50, 0.75, 0.95]
).T

percentiles.to_csv(
    os.path.join(output_folder, "LOTUS_descriptor_percentiles.csv")
)

# Provisional anomaly thresholds
# These are for investigation, NOT automatic exclusion.

conditions = {
    "Very_high_MW": df["Molecular_Weight"] > 1000,
    "Very_low_LogP": df["LogP"] < -5,
    "Very_high_LogP": df["LogP"] > 10,
    "Very_high_TPSA": df["TPSA"] > 250,
    "Very_high_HBD": df["HBD"] > 15,
    "Very_high_HBA": df["HBA"] > 25,
    "Very_high_Rotatable_Bonds": df["Rotatable_Bonds"] > 20,
    "Very_high_Heavy_Atoms": df["Heavy_Atoms"] > 100
}

# Create flags
for name, condition in conditions.items():
    df[name] = condition

flag_columns = list(conditions.keys())

df["Number_of_Quality_Flags"] = df[flag_columns].sum(axis=1)

# Select compounds with at least one flag
flagged = df[df["Number_of_Quality_Flags"] > 0].copy()

# Save flagged compounds
flagged.to_csv(
    os.path.join(output_folder, "LOTUS_flagged_compounds.csv"),
    index=False
)

# Save complete quality assessment report
report_file = os.path.join(
    output_folder,
    "LOTUS_quality_assessment_report.txt"
)

with open(report_file, "w") as report:

    report.write("LOTUS DATABASE QUALITY ASSESSMENT\n")
    report.write("=" * 55 + "\n\n")

    report.write(f"Total compounds: {len(df)}\n")
    report.write(f"Flagged compounds: {len(flagged)}\n")
    report.write(
        f"Compounds without flags: {len(df) - len(flagged)}\n\n"
    )

    report.write("MISSING VALUES\n")
    report.write("-" * 40 + "\n")

    report.write(missing_values.to_string())
    report.write("\n\n")

    report.write("FLAGGED COMPOUND COUNTS\n")
    report.write("-" * 40 + "\n")

    for name, condition in conditions.items():
        report.write(
            f"{name}: {condition.sum()}\n"
        )

    report.write("\nDESCRIPTOR PERCENTILES\n")
    report.write("-" * 40 + "\n")

    report.write(percentiles.round(2).to_string())

    report.write("\n\nIMPORTANT NOTE\n")
    report.write(
        "These thresholds are provisional anomaly flags. "
        "They must not be treated as automatic compound exclusion criteria."
    )

# Display results
print("\n" + "=" * 55)
print("LOTUS QUALITY ASSESSMENT")
print("=" * 55)

print(f"Total compounds: {len(df)}")
print(f"Flagged compounds: {len(flagged)}")
print(f"Compounds without flags: {len(df) - len(flagged)}")

print("\nFLAGGED COMPOUND COUNTS")

for name, condition in conditions.items():
    print(f"{name}: {condition.sum()}")

print("\nMissing values:")
print(missing_values)

print("\nFiles saved successfully:")
print("results/LOTUS_descriptor_percentiles.csv")
print("results/LOTUS_flagged_compounds.csv")
print("results/LOTUS_quality_assessment_report.txt")

print("\nQuality assessment completed.")