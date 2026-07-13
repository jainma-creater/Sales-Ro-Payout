import pandas as pd

# Load data
disb_path = r"c:\Users\Mayank Jain\Desktop\sales-ro-payout\backend\input\Disb Data - May'26 System.xlsx"
ro_path = r"c:\Users\Mayank Jain\Desktop\sales-ro-payout\backend\input\RO -Mayank.xlsx"

# Load RO
ro_df = pd.read_excel(ro_path)
print("=" * 80)
print("🔍 CHECKING ARUNSAHU IN RO MASTER")
print("=" * 80)

arun_in_ro = ro_df[ro_df['LO User name'].astype(str).str.lower().str.strip() == 'arunsahu']
print(f"\nArunSahu in RO Master:")
print(arun_in_ro[['Code', 'Name', 'LO User name']])

# Load FD Data
fd_df = pd.read_excel(disb_path, sheet_name="FD Data")
print("\n" + "=" * 80)
print("🔍 CHECKING ARUNSAHU IN FD DATA")
print("=" * 80)

# Extract LO name part
def extract_lo_name(lo_value):
    """Extract LO user name from FD LO field"""
    if pd.isna(lo_value):
        return None
    lo_str = str(lo_value).strip()
    if "_" in lo_str:
        name_part = lo_str.split("_", 1)[1]
    else:
        name_part = lo_str
    return name_part.lower().strip()

fd_df['LO_Name_Normalized'] = fd_df['LO'].apply(extract_lo_name)

arun_in_fd = fd_df[fd_df['LO_Name_Normalized'] == 'arunsahu']
print(f"\nArunSahu FD records: {len(arun_in_fd)}")
print(f"\nSample FD records for arunsahu:")
print(arun_in_fd[['LO', 'LO_Name_Normalized', 'APPLICANT NAME']].head(20))

# Check all unique LO names in FD that contain "arun"
print("\n" + "=" * 80)
print("🔍 ALL FD LO NAMES CONTAINING 'ARUN'")
print("=" * 80)

arun_variations = fd_df[fd_df['LO_Name_Normalized'].astype(str).str.contains('arun', case=False, na=False)]['LO_Name_Normalized'].unique()
print(f"\nVariations: {arun_variations}")
for var in arun_variations:
    count = len(fd_df[fd_df['LO_Name_Normalized'] == var])
    print(f"  - '{var}': {count} records")

# Check raw LO values for arun
print("\n" + "=" * 80)
print("🔍 RAW FD LO VALUES CONTAINING 'ARUN'")
print("=" * 80)

arun_raw = fd_df[fd_df['LO'].astype(str).str.lower().str.contains('arun', case=False, na=False)]['LO'].unique()
print(f"\nRaw LO values: {sorted(arun_raw)}")

# Load Main Data to check disbursement matching
print("\n" + "=" * 80)
print("🔍 CHECKING ARUNSAHU IN DISB DATA (MAIN)")
print("=" * 80)

main_df = pd.read_excel(disb_path, sheet_name="Main Data")
main_df['LO_Normalized'] = main_df['LO'].astype(str).str.lower().str.strip()

arun_in_main = main_df[main_df['LO_Normalized'].astype(str).str.contains('arunsahu', case=False, na=False)]
print(f"\nArunSahu records in Main Data: {len(arun_in_main)}")
print(f"Sample records:")
cols_to_show = [col for col in ['LO', 'ZONE', 'Zone1', 'Total Disb lka'] if col in arun_in_main.columns]
print(arun_in_main[cols_to_show].head(10))

# Check all FD counts summary
print("\n" + "=" * 80)
print("📊 FD COUNT SUMMARY")
print("=" * 80)

fd_counts = fd_df[fd_df['LO_Name_Normalized'].notna()].groupby('LO_Name_Normalized').size().reset_index(name='FD_Count')
fd_counts_sorted = fd_counts.sort_values('FD_Count', ascending=False)

print(f"\nTotal unique LO names in FD: {len(fd_counts)}")
print(f"\nTop 20 by FD count:")
print(fd_counts_sorted.head(20))

print(f"\nEmployees with FD > 3: {len(fd_counts_sorted[fd_counts_sorted['FD_Count'] > 3])}")

# Now check in RO
print("\n" + "=" * 80)
print("🔍 FD MATCHES WITH RO MASTER")
print("=" * 80)

ro_lo_names = set(ro_df['LO User name'].astype(str).str.lower().str.strip())
fd_lo_names = set(fd_counts['LO_Name_Normalized'])

matched = ro_lo_names & fd_lo_names
print(f"\nFD LO names that match RO: {len(matched)}")
print(f"Sample matches: {list(matched)[:10]}")

unmatched_fd = fd_lo_names - ro_lo_names
print(f"\nFD LO names NOT in RO: {len(unmatched_fd)}")
print(f"Sample unmatched: {list(unmatched_fd)[:10]}")
