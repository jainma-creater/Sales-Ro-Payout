import pandas as pd

disb_file = r"c:\Users\Mayank Jain\Desktop\sales-ro-payout\backend\input\Disb Data - May'26 System.xlsx"

print("=" * 100)
print("📋 DISB DATA SHEET 3")
print("=" * 100)

df_sheet3 = pd.read_excel(disb_file, sheet_name='Sheet3')
print(f"Shape: {df_sheet3.shape}")
print(f"Columns: {df_sheet3.columns.tolist()}")
print(f"\nData:")
print(df_sheet3.to_string())

# Check what names are in Sheet3
if 'Row Labels' in df_sheet3.columns:
    names = df_sheet3['Row Labels'].unique()
    print(f"\n\nUnique names in Sheet3:")
    for name in names:
        print(f"  - {name}")
