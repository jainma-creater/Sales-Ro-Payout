import pandas as pd

disb_path = "Disb Data - May'26 System.xlsx"
disb_df = pd.read_excel(disb_path, sheet_name="Main Data")
disb_df.columns = [str(col).strip() for col in disb_df.columns]

# Filter HL Zone
zone_hl = disb_df[disb_df['ZONE'].astype(str).str.contains('HL', case=False, na=False)].copy()

print("="*80)
print("ORIGINAL LO FIELD ANALYSIS")
print("="*80)

print(f"\nSample LO values from HL Zone:")
lo_samples = zone_hl['LO'].unique()[:20]
for lo in lo_samples:
    print(f"  {lo}")

print(f"\nTotal unique LO values: {zone_hl['LO'].nunique()}")
print(f"Total HL records: {len(zone_hl)}")

# Group by LO to see the distribution
print(f"\n\nTop 10 LO by record count:")
print(zone_hl['LO'].value_counts().head(10))

# Check if LO contains underscores
has_underscore = zone_hl['LO'].astype(str).str.contains('_', na=False).sum()
print(f"\n\nLO values with underscores: {has_underscore}")
print(f"LO values without underscores: {len(zone_hl) - has_underscore}")
