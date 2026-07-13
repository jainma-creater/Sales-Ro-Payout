import pandas as pd

ro_file = r"c:\Users\Mayank Jain\Desktop\sales-ro-payout\backend\input\RO -Mayank.xlsx"

# Check all sheets
xl = pd.ExcelFile(ro_file)
print("=" * 100)
print("📋 RO FILE SHEETS")
print("=" * 100)
print(f"Available sheets: {xl.sheet_names}")

# Read Sheet 3 (index 2)
if len(xl.sheet_names) > 2:
    sheet3_name = xl.sheet_names[2]
    print(f"\n📄 SHEET 3: '{sheet3_name}'")
    print("=" * 100)
    
    df_sheet3 = pd.read_excel(ro_file, sheet_name=sheet3_name)
    print(f"Shape: {df_sheet3.shape}")
    print(f"Columns: {df_sheet3.columns.tolist()}")
    print(f"\nFirst 20 rows:")
    print(df_sheet3.head(20))
    
    # Count unique names
    if 'Name' in df_sheet3.columns:
        print(f"\nUnique names in Sheet 3: {df_sheet3['Name'].nunique()}")
        print(f"Total records: {len(df_sheet3)}")
        print("\nSample names:")
        print(df_sheet3['Name'].head(20).tolist())
else:
    print("❌ Sheet 3 not found")

# Also show the 6 clawback employees from reference
print("\n" + "=" * 100)
print("🔴 CLAWBACK EMPLOYEES FROM REFERENCE")
print("=" * 100)

clawback_names = [
    'Sakthivelavan',
    'Birendra Patel',
    'Chandu M',
    'Shubham Satish Mahankar',
    'Suresh Kumar Sivakoti',
    'Mahender Vanga'
]

print("Names that should have clawback:")
for name in clawback_names:
    print(f"  - {name}")
