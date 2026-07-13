import pandas as pd

disb_file = r"c:\Users\Mayank Jain\Desktop\sales-ro-payout\backend\input\Disb Data - May'26 System.xlsx"
ref_file = r"c:\Users\Mayank Jain\Downloads\RO Inct - May'26.xlsx"

print("=" * 100)
print("📋 DISB DATA SHEETS")
print("=" * 100)

xl_disb = pd.ExcelFile(disb_file)
print(f"Disb Data sheets: {xl_disb.sheet_names}")

for idx, sheet in enumerate(xl_disb.sheet_names):
    print(f"\n  Sheet {idx}: '{sheet}'")

print("\n" + "=" * 100)
print("📋 REFERENCE FILE SHEETS")
print("=" * 100)

xl_ref = pd.ExcelFile(ref_file)
print(f"Reference file sheets: {xl_ref.sheet_names}")

# Check if reference has a Sheet 3 with bounce info
if len(xl_ref.sheet_names) > 2:
    sheet3_name = xl_ref.sheet_names[2]
    print(f"\nSheet 3 is: '{sheet3_name}'")
    df = pd.read_excel(ref_file, sheet_name=sheet3_name)
    print(f"Shape: {df.shape}")
    print(df.head())

# The main sheet should have the clawback info
print("\n" + "=" * 100)
print("🔴 EMPLOYEES WITH CLAWBACK FROM REFERENCE (Sheet 1)")
print("=" * 100)

ref_df = pd.read_excel(ref_file)
clawback_emps = ref_df[ref_df['1st Time Bounce'] == 'Yes'][['Code', 'Name', '1st Time Bounce']].copy()
print(clawback_emps.to_string(index=False))
