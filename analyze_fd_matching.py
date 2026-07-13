import pandas as pd

# Load data
disb_path = r"c:\Users\Mayank Jain\Desktop\sales-ro-payout\backend\input\Disb Data - May'26 System.xlsx"
ro_path = r"c:\Users\Mayank Jain\Desktop\sales-ro-payout\backend\input\RO -Mayank.xlsx"

# Load RO
ro_df = pd.read_excel(ro_path)

# Load FD Data
fd_df = pd.read_excel(disb_path, sheet_name="FD Data")

print("=" * 80)
print("🔍 FD DATA MATCHING ANALYSIS")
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

def extract_code(lo_value):
    """Extract code from FD LO field"""
    if pd.isna(lo_value):
        return None
    lo_str = str(lo_value).strip()
    if "_" in lo_str:
        code_part = lo_str.split("_", 1)[0]
        try:
            return int(code_part)
        except:
            return None
    return None

fd_df['LO_Name_Normalized'] = fd_df['LO'].apply(extract_lo_name)
fd_df['LO_Code'] = fd_df['LO'].apply(extract_code)

print(f"\n📊 Total FD records: {len(fd_df)}")

# Create mapping for RO names and codes
ro_names = set(ro_df['LO User name'].astype(str).str.lower().str.strip())
ro_codes = set(ro_df['Code'].astype(int))

print(f"\nRO Master info:")
print(f"  - Total employees: {len(ro_df)}")
print(f"  - Unique LO User names: {len(ro_names)}")
print(f"  - Unique Codes: {len(ro_codes)}")

# Analyze FD data
print(f"\n📊 FD Data structure:")
print(f"  - Total records: {len(fd_df)}")
print(f"  - Unique LO names: {fd_df['LO_Name_Normalized'].nunique()}")
print(f"  - Records with extracted code: {fd_df['LO_Code'].notna().sum()}")

# Check matching by different methods
fd_by_name = fd_df[fd_df['LO_Name_Normalized'].isin(ro_names)]
fd_by_code = fd_df[fd_df['LO_Code'].isin(ro_codes)]
fd_by_either = pd.concat([fd_by_name, fd_by_code]).drop_duplicates()

print(f"\n✅ MATCHING RESULTS:")
print(f"  - Matched by LO User name: {len(fd_by_name)} records")
print(f"  - Matched by Code: {len(fd_by_code)} records")
print(f"  - Matched by either: {len(fd_by_either)} records")
print(f"  - ❌ Unmatched: {len(fd_df) - len(fd_by_either)} records")

# Show sample unmatched
unmatched = fd_df[~fd_df.index.isin(fd_by_either.index)]
print(f"\n🔍 Sample unmatched FD records:")
print(unmatched[['LO', 'LO_Name_Normalized', 'LO_Code']].head(20))

# Check if numeric values in LO field should match Code
print(f"\n" + "=" * 80)
print("🔍 NUMERIC LO ANALYSIS")
print("=" * 80)

numeric_lo = fd_df[fd_df['LO_Name_Normalized'].str.isnumeric() == True]
print(f"\nFD records with purely numeric LO: {len(numeric_lo)}")
if len(numeric_lo) > 0:
    print(numeric_lo[['LO', 'LO_Name_Normalized']].head(10))

# Check code-name combinations
print(f"\n" + "=" * 80)
print("📊 SAMPLE DATA WITH BOTH NAME AND CODE")
print("=" * 80)

sample = fd_df[fd_df['LO_Code'].notna()].head(20)
print(sample[['LO', 'LO_Code', 'LO_Name_Normalized']])

# Check if any matched employees from our combined match
print(f"\n" + "=" * 80)
print("✅ ARUNSAHU SPECIFIC CHECK")
print("=" * 80)

arun_fd = fd_df[fd_df['LO_Name_Normalized'] == 'arunsahu']
arun_ro = ro_df[ro_df['LO User name'].astype(str).str.lower().str.strip() == 'arunsahu']

print(f"\nArunSahu in FD Data: {len(arun_fd)} records")
print(f"ArunSahu in RO Master: {len(arun_ro)} records")
if len(arun_ro) > 0:
    print(f"  Code: {arun_ro['Code'].values[0]}")
