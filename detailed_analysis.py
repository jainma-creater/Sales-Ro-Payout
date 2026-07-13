import sys
sys.path.insert(0, 'c:/Users/Mayank Jain/Desktop/sales-ro-payout/backend')

import pandas as pd

# Load files
disb_path = "c:/Users/Mayank Jain/Desktop/sales-ro-payout/Disb Data - May'26 System.xlsx"
disb_df = pd.read_excel(disb_path, sheet_name="Main Data")
zone_hl = disb_df[disb_df['ZONE'].astype(str).str.contains('HL', case=False, na=False)].copy()

payout_path = "c:/Users/Mayank Jain/Desktop/sales-ro-payout/backend/output/Payout_Report.xlsx"
payout_df = pd.read_excel(payout_path, sheet_name=0)

print("="*80)
print("⚠️  CRITICAL ANALYSIS: WHERE IS THE MISSING DATA?")
print("="*80)

print("\n1. ORIGINAL DATA BREAKDOWN:")
print(f"   Total HL Disb (₹): ₹{(zone_hl['Total Disb lka'].sum() * 100000):,.0f}")
print(f"   Average per transaction: ₹{(zone_hl['Total Disb lka'].sum() * 100000 / len(zone_hl)):,.0f}")

print("\n2. OUR PAYOUT REPORT:")
print(f"   Total Payout (₹): ₹{payout_df['Payout (₹)'].sum():,.0f}")
print(f"   Total w/ FD Inc: ₹{payout_df['Total Inc (₹)'].sum():,.0f}")
print(f"   Total Final Amount: ₹{payout_df['Final Amount (₹)'].sum():,.0f}")

print("\n3. EMPLOYEE MATCHING:")
print(f"   Unique LOs in Original HL data: {zone_hl['LO'].nunique()}")
print(f"   Employees in RO Master: {len(payout_df)}")
print(f"   Employees with data in our report: {(payout_df['Overall Disb'] > 0).sum()}")

print("\n4. EMPLOYEES WITH PAYOUT:")
payout_nonzero = payout_df[payout_df['Payout (₹)'] > 0]
print(f"   Total: {len(payout_nonzero)}")
if len(payout_nonzero) > 0:
    print(f"   Sample:")
    print(payout_nonzero[['Employee Name', 'Overall Disb', 'Total HL Disb', 'Payout (₹)']].head(10).to_string())

print("\n5. LO FIELD ANALYSIS (from original data):")
lo_summary = zone_hl.groupby('LO').agg({
    'Total Disb lka': 'sum',
    'APP_NO': 'count'
}).rename(columns={'APP_NO': 'Transaction_Count'}).sort_values('Total Disb lka', ascending=False)

print(f"   Top 10 LOs by Total Disb:")
print(lo_summary.head(10).to_string())

print("\n6. ❌ PROBLEM IDENTIFIED:")
print("""
   The original data has 2635 HL Zone records with 7556.45 L total disbursement.
   But our Payout Report only shows 13.13 L total payout.
   
   This is a 99.8% DATA LOSS! 
   
   POSSIBLE CAUSES:
   a) The LO field format doesn't match between RO Master and Disb Data
   b) The employee code extraction logic is broken
   c) The policy rates are too low/zero for most employees
   d) The MOB Category calculation is filtering out employees incorrectly
   
   ACTION NEEDED:
   - Check employee code matching between RO and Disb Data
   - Verify policy rate assignments
   - Check MOB Category logic
""")

print("\n7. MATCHING RO vs DISB:")
ro_path = "c:/Users/Mayank Jain/Desktop/sales-ro-payout/RO -Mayank.xlsx"
ro_df = pd.read_excel(ro_path, sheet_name=0)
ro_df.columns = [str(col).strip() for col in ro_df.columns]

print(f"\n   RO Master:")
print(f"     - Employees: {len(ro_df)}")
if 'LO User name' in ro_df.columns:
    print(f"     - Sample LO User names: {ro_df['LO User name'].head(3).tolist()}")
if 'Code' in ro_df.columns:
    print(f"     - Sample Codes: {ro_df['Code'].head(3).tolist()}")

print(f"\n   Original Disb LOs:")
print(f"     - Sample LOs: {zone_hl['LO'].head(3).tolist()}")
