
import os
import pandas as pd
import matplotlib.pyplot as plt

# Project files
input_file = os.path.join(
    "data", "processed",
    "LOTUS_unique_molecular_descriptors.csv"
)

figure_folder = "figures"
os.makedirs(figure_folder, exist_ok=True)

# Load descriptor dataset
print("Loading LOTUS molecular descriptor dataset...")

df = pd.read_csv(input_file)

print(f"Total compounds: {len(df)}")

# Confirm required columns
required_columns = [
    "Molecular_Weight",
    "LogP",
    "TPSA",
    "HBD",
    "HBA",
    "Rotatable_Bonds",
    "Heavy_Atoms"
]

missing = [col for col in required_columns if col not in df.columns]

if missing:
    raise ValueError(f"Missing columns: {missing}")

# Remove rows with missing descriptor values
df = df.dropna(subset=required_columns)

# General plot settings
plt.rcParams.update({
    "figure.figsize": (9, 6),
    "font.size": 11,
    "axes.titlesize": 14,
    "axes.labelsize": 12,
    "savefig.dpi": 300
})

print("\nGenerating chemical-space figures...")

# 1. Molecular weight distribution
plt.figure()

plt.hist(
    df["Molecular_Weight"],
    bins=60,
    edgecolor="black"
)

plt.xlabel("Molecular Weight (g/mol)")
plt.ylabel("Number of Compounds")
plt.title("Molecular Weight Distribution of LOTUS Compounds")

plt.tight_layout()
plt.savefig(
    os.path.join(figure_folder, "01_molecular_weight_distribution.png")
)
plt.close()

# 2. LogP distribution
plt.figure()

plt.hist(
    df["LogP"],
    bins=60,
    edgecolor="black"
)

plt.xlabel("LogP")
plt.ylabel("Number of Compounds")
plt.title("LogP Distribution of LOTUS Compounds")

plt.tight_layout()
plt.savefig(
    os.path.join(figure_folder, "02_logp_distribution.png")
)
plt.close()

# 3. TPSA distribution
plt.figure()

plt.hist(
    df["TPSA"],
    bins=60,
    edgecolor="black"
)

plt.xlabel("TPSA (Å²)")
plt.ylabel("Number of Compounds")
plt.title("TPSA Distribution of LOTUS Compounds")

plt.tight_layout()
plt.savefig(
    os.path.join(figure_folder, "03_tpsa_distribution.png")
)
plt.close()

# 4. Molecular weight versus LogP
plt.figure()

plt.scatter(
    df["Molecular_Weight"],
    df["LogP"],
    alpha=0.15,
    s=5
)

plt.xlabel("Molecular Weight (g/mol)")
plt.ylabel("LogP")
plt.title("Molecular Weight versus LogP")

plt.tight_layout()
plt.savefig(
    os.path.join(figure_folder, "04_mw_vs_logp.png")
)
plt.close()

# 5. Molecular weight versus TPSA
plt.figure()

plt.scatter(
    df["Molecular_Weight"],
    df["TPSA"],
    alpha=0.15,
    s=5
)

plt.xlabel("Molecular Weight (g/mol)")
plt.ylabel("TPSA (Å²)")
plt.title("Molecular Weight versus TPSA")

plt.tight_layout()
plt.savefig(
    os.path.join(figure_folder, "05_mw_vs_tpsa.png")
)
plt.close()

# Print descriptive statistics
print("\nCHEMICAL SPACE SUMMARY")
print("=" * 50)

print(
    df[required_columns]
    .describe()
    .round(2)
)

print("\nFigures saved successfully in:")
print(figure_folder)

print("\nChemical-space visualisation completed.")
