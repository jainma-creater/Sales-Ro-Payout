import pandas as pd

# Check if "1st Time Bounce" exists in the source data
disb_path = r"c:\Users\Mayank Jain\Desktop\sales-ro-payout\backend\input\Disb Data - May'26 System.xlsx"
ro_path = r"c:\Users\Mayank Jain\Desktop\sales-ro-payout\backend\input\RO -Mayank.xlsx"

print("=" * 80)
print("🔍 CHECKING FOR '1ST TIME BOUNCE' DATA")
print("=" * 80)

# Check RO Master
print("\nChecking RO Master columns:")
ro_df = pd.read_excel(ro_path)
print(f"Columns: {ro_df.columns.tolist()}")
if '1st Time Bounce' in ro_df.columns:
    print("✅ FOUND '1st Time Bounce' in RO Master!")
else:
    print("❌ '1st Time Bounce' NOT in RO Master")

# Check Disb Data sheets
print("\nChecking Disb Data sheets:")
xl = pd.ExcelFile(disb_path)
print(f"Sheet names: {xl.sheet_names}")

for sheet in xl.sheet_names:
    df = pd.read_excel(disb_path, sheet_name=sheet)
    print(f"\n{sheet}:")
    print(f"  Columns: {df.columns.tolist()}")
    if '1st Time Bounce' in df.columns:
        print(f"  ✅ FOUND '1st Time Bounce'!")
        print(f"  Values: {df['1st Time Bounce'].unique()}")
    elif 'bounce' in str(df.columns).lower():
        bounce_cols = [col for col in df.columns if 'bounce' in col.lower()]
        print(f"  Found bounce-related columns: {bounce_cols}")
