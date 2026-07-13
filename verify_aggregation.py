import sys
sys.path.insert(0, 'backend')

import pandas as pd
import re

# Load files
disb_path = "Disb Data - May'26 System.xlsx"
ro_path = "RO -Mayank.xlsx"

disb_df = pd.read_excel(disb_path, sheet_name="Main Data")
disb_df.columns = [str(col).strip() for col in disb_df.columns]
zone_hl = disb_df[disb_df['ZONE'].astype(str).str.contains('HL', case=False, na=False)].copy()

ro_df = pd.read_excel(ro_path, sheet_name=0)
ro_df.columns = [str(col).strip() for col in ro_df.columns]

# Extract codes
def extract_code(lo_value):
    lo_str = str(lo_value).strip()
    numbers = re.findall(r'\d+', lo_str)
    if numbers:
        return int(max(numbers, key=len))
    return None

zone_hl['Extracted_Code'] = zone_hl['LO'].apply(extract_code)
zone_hl_clean = zone_hl[zone_hl['Extracted_Code'].notna()].copy()

# Group by LO (as done in disb_reader)
print("="*80)
print("DISBURSEMENT AGGREGATION ANALYSIS")
print("="*80)

# Recreate disb_reader logic
df_by_source = zone_hl_clean.groupby(["LO", "SOURCE"]).agg({
    "Total Disb lka": "sum"
}).reset_index()

print("\n1. BY SOURCE BREAKDOWN:")
print(f"   Self_Sourced: {(df_by_source[df_by_source['SOURCE'] == 'Self_Sourced']['Total Disb lka'].sum()):.2f} L")
print(f"   Key_Partner: {(df_by_source[df_by_source['SOURCE'] == 'Key_Partner']['Total Disb lka'].sum()):.2f} L")
print(f"   Total: {df_by_source['Total Disb lka'].sum():.2f} L")

# Pivot
df_pivot = df_by_source.pivot_table(
    index="LO",
    columns="SOURCE",
    values="Total Disb lka",
    fill_value=0
).reset_index()

df_pivot['Total'] = df_pivot.get('Self_Sourced', 0) + df_pivot.get('Key_Partner', 0)

print("\n2. PIVOT RESULT:")
print(f"   Total rows: {len(df_pivot)}")
print(f"   Total disbursement: {df_pivot['Total'].sum():.2f} L")
print(f"\n   Sample rows (top 5 by total):")
sample = df_pivot.nlargest(5, 'Total')[['LO', 'Self_Sourced', 'Key_Partner', 'Total']]
print(sample.to_string())

# Now merge with RO codes
df_pivot['Extracted_Code'] = df_pivot['LO'].apply(extract_code)
df_pivot_clean = df_pivot[df_pivot['Extracted_Code'].notna()].copy()

print("\n3. AFTER CODE EXTRACTION:")
print(f"   Total rows: {len(df_pivot_clean)}")
print(f"   Total disbursement: {df_pivot_clean['Total'].sum():.2f} L")

# Merge with RO
merged = pd.merge(
    ro_df,
    df_pivot_clean[['Extracted_Code', 'Total', 'Self_Sourced', 'Key_Partner']],
    left_on="Code",
    right_on="Extracted_Code",
    how="left"
)

print("\n4. AFTER MERGE WITH RO MASTER:")
print(f"   Total employees in RO: {len(merged)}")
print(f"   Employees with HL data: {(merged['Total'] > 0).sum()}")
print(f"   Total disbursement after merge: {merged['Total'].fillna(0).sum():.2f} L")

# Check if values are being preserved
print("\n5. VALUE PRESERVATION CHECK:")
print(f"   Original HL total: {zone_hl_clean['Total Disb lka'].sum():.2f} L")
print(f"   After grouping by LO: {df_pivot['Total'].sum():.2f} L")
print(f"   After merge with RO: {merged['Total'].fillna(0).sum():.2f} L")

if abs(zone_hl_clean['Total Disb lka'].sum() - merged['Total'].fillna(0).sum()) > 0.01:
    print(f"   ⚠️  WARNING: Data loss detected!")

# Check what our report shows
print("\n\n6. OUR GENERATED REPORT:")
payout_path = "backend/output/Payout_Report.xlsx"
payout_df = pd.read_excel(payout_path, sheet_name=0)

print(f"   Total employees: {len(payout_df)}")
print(f"   Total Overall Disb (L): {payout_df['Overall Disb'].sum():.2f} L")
print(f"   Total Payout (₹): {payout_df['Payout (₹)'].sum():,.0f}")
print(f"   Total Payout (L): {(payout_df['Payout (₹)'].sum() / 100000):.2f} L")

# Check policy rate impact
policy_path = "Policy - Sales RO.xlsx"
policy_df = pd.read_excel(policy_path, sheet_name=0)
print(f"\n   Policy file columns: {policy_df.columns.tolist()}")
print(f"   Policy file sample:")
print(policy_df.head(3).to_string())

print("\n\n7. HYPOTHESIS:")
print(f"""
   Original HL data: 7556.45 L
   Our report total: 13.13 L
   
   Possible causes for 99.8% loss:
   a) Policy rates are 0 or extremely low for most employees
   b) MOB Category filtering is too strict
   c) Data is being grouped incorrectly
   d) Formula calculation has a bug (dividing instead of multiplying?)
   
   ACTION: Check payout_engine.py to see how Payout is calculated
""")
