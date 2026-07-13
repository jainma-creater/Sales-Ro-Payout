import pandas as pd

disb_path = "Disb Data - May'26 System.xlsx"
disb_df = pd.read_excel(disb_path, sheet_name="Main Data")
disb_df.columns = [str(col).strip() for col in disb_df.columns]

# Filter HL Zone
zone_hl = disb_df[disb_df['ZONE'].astype(str).str.contains('HL', case=False, na=False)].copy()

def extract_lo_username(lo_value):
    """Extract username from LO field"""
    lo_str = str(lo_value).strip()
    # Try to split by underscore
    parts = lo_str.split("_")
    if len(parts) > 1:
        # Return everything after first underscore (the username part)
        return "_".join(parts[1:]).lower().strip()
    # If no underscore, return as is (already a username)
    return lo_str.lower().strip()

zone_hl['LO_Username_Test'] = zone_hl['LO'].apply(extract_lo_username)

print("="*80)
print("EXTRACTION TEST")
print("="*80)

print(f"\nSample extractions:")
samples = zone_hl[['LO', 'LO_Username_Test']].drop_duplicates().head(15)
print(samples.to_string())

# Now check RO Master
ro_path = "RO -Mayank.xlsx"
ro_df = pd.read_excel(ro_path, sheet_name=0)
ro_df.columns = [str(col).strip() for col in ro_df.columns]

print(f"\n\nRO Master LO User names (first 15):")
print(ro_df['LO User name'].head(15).tolist())

# Normalize for matching
ro_names = set(ro_df['LO User name'].str.lower().str.strip().unique())
extracted_names = set(zone_hl['LO_Username_Test'].unique())

matches = ro_names & extracted_names
only_in_disb = extracted_names - ro_names
only_in_ro = ro_names - extracted_names

print(f"\n\nMATCHING ANALYSIS:")
print(f"  Extracted names from Disb: {len(extracted_names)}")
print(f"  RO LO User names: {len(ro_names)}")
print(f"  Matches: {len(matches)}")
print(f"  Sample matches: {list(matches)[:10]}")

print(f"\n  Only in Disb (not in RO): {len(only_in_disb)}")
print(f"  Sample: {list(only_in_disb)[:10]}")

print(f"\n  Only in RO (not in Disb): {len(only_in_ro)}")
print(f"  Sample: {list(only_in_ro)[:10]}")

# Calculate matching percentage
match_pct = (len(matches) / len(extracted_names)) * 100 if len(extracted_names) > 0 else 0
print(f"\n  ✅ Match rate: {match_pct:.1f}%")
