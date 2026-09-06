import pandas as pd
from pathlib import Path

INPUT_FILE = Path("data/online_retail_II.xlsx")
OUTPUT_FILE = Path("data/online_retail_II_full.csv")

# Read both sheets
sheets = pd.read_excel(INPUT_FILE, sheet_name=None)

print("Sheets found:")
for name, df in sheets.items():
    print(f"  {name}: {len(df):,} rows")

# Combine both sheets
full_data = pd.concat(sheets.values(), ignore_index=True)

print(f"\nCombined rows: {len(full_data):,}")
print(f"Columns: {list(full_data.columns)}")

# Save combined dataset
full_data.to_csv(OUTPUT_FILE, index=False)

print(f"\nSaved: {OUTPUT_FILE}")
