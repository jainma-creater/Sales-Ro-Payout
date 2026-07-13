import pandas as pd

policy_path = "Policy - Sales RO.xlsx"

# Try different sheet names
xls = pd.ExcelFile(policy_path)
print("="*80)
print("POLICY FILE ANALYSIS")
print("="*80)
print(f"\nAvailable sheets: {xls.sheet_names}")

# Read first sheet
df = pd.read_excel(policy_path, sheet_name=0)

print(f"\nFirst sheet shape: {df.shape}")
print(f"Columns: {df.columns.tolist()}")

print("\n\nFull content (first 30 rows):")
print(df.head(30).to_string())

# Try reading without headers
df_no_header = pd.read_excel(policy_path, sheet_name=0, header=None)
print("\n\n" + "="*80)
print("RAW DATA (no header)")
print("="*80)
print(df_no_header.head(30).to_string())

# Look for numeric rows
print("\n\n" + "="*80)
print("LOOKING FOR POLICY DATA")
print("="*80)

for idx in range(len(df_no_header)):
    row = df_no_header.iloc[idx]
    # Print rows that contain numbers in 2+ columns
    numeric_count = sum(1 for val in row if isinstance(val, (int, float)) and pd.notna(val))
    if numeric_count >= 2:
        print(f"Row {idx}: {row.tolist()}")
