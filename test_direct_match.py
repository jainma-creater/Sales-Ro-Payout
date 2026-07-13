import pandas as pd

disb_path = "Disb Data - May'26 System.xlsx"
disb_df = pd.read_excel(disb_path, sheet_name="Main Data")
disb_df.columns = [str(col).strip() for col in disb_df.columns]

zone_hl = disb_df[disb_df['ZONE'].astype(str).str.contains('HL', case=False, na=False)].copy()

ro_path = "RO -Mayank.xlsx"
ro_df = pd.read_excel(ro_path, sheet_name=0)
ro_df.columns = [str(col).strip() for col in ro_df.columns]

print("="*80)
print("DIRECT LO MATCHING TEST")
print("="*80)

# Get unique LOs from both
disb_los = set(zone_hl['LO'].unique())
ro_los = set(ro_df['LO User name'].unique())

# Exact match
exact_matches = disb_los & ro_los
only_in_disb = disb_los - ro_los
only_in_ro = ro_los - disb_los

print(f"\nDisb unique LOs: {len(disb_los)}")
print(f"RO unique LOs: {len(ro_los)}")

print(f"\nExact matches: {len(exact_matches)}")
print(f"Sample exact matches: {list(exact_matches)[:10]}")

print(f"\nOnly in Disb (not in RO): {len(only_in_disb)}")
print(f"Sample: {list(only_in_disb)[:10]}")

print(f"\nOnly in RO (not in Disb): {len(only_in_ro)}")
print(f"Sample: {list(only_in_ro)[:10]}")

match_pct = (len(exact_matches) / len(disb_los)) * 100
print(f"\n✅ Match rate: {match_pct:.1f}%")

# Now let's test case-insensitive matching
disb_los_lower = set(str(lo).lower() for lo in disb_los)
ro_los_lower = set(str(lo).lower() for lo in ro_los)

case_insensitive_matches = disb_los_lower & ro_los_lower
print(f"\n\nCase-insensitive exact matches: {len(case_insensitive_matches)}")
match_pct_ci = (len(case_insensitive_matches) / len(disb_los_lower)) * 100
print(f"Match rate (case-insensitive): {match_pct_ci:.1f}%")
