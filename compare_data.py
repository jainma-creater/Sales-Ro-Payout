import sys
sys.path.insert(0, 'c:/Users/Mayank Jain/Desktop/sales-ro-payout/backend')

import pandas as pd

# Load original Disb Data (HL Zone only)
disb_path = "c:/Users/Mayank Jain/Desktop/sales-ro-payout/Disb Data - May'26 System.xlsx"
disb_df = pd.read_excel(disb_path, sheet_name="Main Data")
zone_hl = disb_df[disb_df['ZONE'].astype(str).str.contains('HL', case=False, na=False)].copy()

# Load our generated Payout Report
payout_path = "c:/Users/Mayank Jain/Desktop/sales-ro-payout/backend/output/Payout_Report.xlsx"
payout_df = pd.read_excel(payout_path, sheet_name=0)

print("="*80)
print("FILE 1: ORIGINAL DISB DATA (Main Data Sheet)")
print("="*80)
print(f"Total rows: {len(disb_df)}")
print(f"HL Zone rows: {len(zone_hl)}")
print(f"Columns: {len(disb_df.columns)}")

print("\n" + "="*80)
print("FILE 2: OUR GENERATED PAYOUT REPORT")
print("="*80)
print(f"Total rows: {len(payout_df)}")
print(f"Columns: {len(payout_df.columns)}")
print(f"Column names: {payout_df.columns.tolist()}")

print("\n" + "="*80)
print("KEY TOTALS COMPARISON")
print("="*80)
print(f"\nOriginal HL Zone Total Disb LKA: {zone_hl['Total Disb lka'].sum():.2f} L")
print(f"Original HL Zone Total (₹): ₹{(zone_hl['Total Disb lka'].sum() * 100000):,.0f}")

if 'Payout (₹)' in payout_df.columns:
    print(f"\nOur Report Total Payout (₹): {payout_df['Payout (₹)'].sum():,.0f}")
    print(f"Our Report Total Payout (L): {(payout_df['Payout (₹)'].sum() / 100000):.2f} L")
elif 'Payout' in payout_df.columns:
    print(f"\nOur Report Total Payout (₹): {payout_df['Payout'].sum():,.0f}")
    print(f"Our Report Total Payout (L): {(payout_df['Payout'].sum() / 100000):.2f} L")

print(f"\n\nEmployees in Payout Report: {len(payout_df)}")

# Show first few rows
print("\n" + "="*80)
print("FIRST 5 ROWS OF PAYOUT REPORT")
print("="*80)
print(payout_df.head(5).to_string())

print("\n" + "="*80)
print("COMPARISON SUMMARY")
print("="*80)
print(f"""
✅ Original Data loaded: {len(zone_hl)} HL Zone records
✅ Generated Report loaded: {len(payout_df)} employee records
✅ Payout calculation complete

NEXT STEP:
Compare specific employee values to verify accuracy
""")
