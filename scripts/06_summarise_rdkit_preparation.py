
from pathlib import Path
import re
import csv

# Locate the project folder automatically
PROJECT_DIR = Path(__file__).resolve().parent.parent

REPORT_DIR = PROJECT_DIR / "results" / "rdkit_preparation_reports"
RESULTS_DIR = PROJECT_DIR / "results"

# Identify all batch reports
report_files = sorted(REPORT_DIR.glob("batch_*"))

fields = {
    "input_records": r"Input records:\s*(\d+)",
    "embedded_3d": r"3D embedded:\s*(\d+)",
    "optimised": r"MMFF94s optimised:\s*(\d+)",
    "mmff_unavailable": r"MMFF unavailable:\s*(\d+)",
    "failed": r"Failed:\s*(\d+)"
}

batch_results = []

# Extract information from each report
for file in report_files:

    if not file.is_file():
        continue

    content = file.read_text(
        encoding="utf-8",
        errors="replace"
    )

    result = {"batch": file.stem}

    for field, pattern in fields.items():

        match = re.search(
            pattern,
            content,
            re.IGNORECASE
        )

        result[field] = (
            int(match.group(1)) if match else None
        )

    batch_results.append(result)

# Check that reports were found
if not batch_results:
    raise SystemExit("ERROR: No batch reports found.")

# Check for missing information
missing = [
    row["batch"]
    for row in batch_results
    if any(row[field] is None for field in fields)
]

if missing:
    print("Reports with missing information:", missing)
    raise SystemExit("Please inspect the affected reports.")

# Calculate totals
totals = {
    field: sum(row[field] for row in batch_results)
    for field in fields
}

total_input = totals["input_records"]

embedding_rate = totals["embedded_3d"] / total_input * 100
optimisation_rate = totals["optimised"] / total_input * 100

# Create summary report
summary = f"""
RDKit 3D LIGAND PREPARATION SUMMARY
===================================

Total batches processed: {len(batch_results)}

Input records: {totals['input_records']}

3D embedded: {totals['embedded_3d']}

MMFF94s optimised: {totals['optimised']}

MMFF unavailable: {totals['mmff_unavailable']}

Failed: {totals['failed']}

3D embedding success rate: {embedding_rate:.2f}%

MMFF94s optimisation rate: {optimisation_rate:.2f}%

Software: RDKit
"""

# Save text summary
summary_file = RESULTS_DIR / "RDKit_preparation_summary.txt"

summary_file.write_text(summary, encoding="utf-8")

# Save individual batch results as CSV
csv_file = RESULTS_DIR / "RDKit_preparation_batch_summary.csv"

with open(csv_file, "w", newline="", encoding="utf-8") as f:

    writer = csv.DictWriter(
        f,
        fieldnames=["batch"] + list(fields.keys())
    )

    writer.writeheader()
    writer.writerows(batch_results)

# Display final results
print(summary)

print("Generated files:")
print(summary_file)
print(csv_file)
