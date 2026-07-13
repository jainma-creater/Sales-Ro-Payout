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

print("="*80)
print("CODE MATCHING ANALYSIS")
print("="*80)

# Extract codes from LO field
def extract_code(lo_value):
    lo_str = str(lo_value).strip()
    parts = lo_str.split("_")
    numbers = re.findall(r'\d+', lo_str)
    if numbers:
        numbers_sorted = sorted(numbers, key=len, reverse=True)
        try:
            return int(numbers_sorted[0])
        except ValueError:
            pass
    try:
        return int(parts[0])
    except ValueError:
        pass
    if len(parts) > 1:
        try:
            return int(parts[-1])
        except ValueError:
            pass
    return None

zone_hl['Extracted_Code'] = zone_hl['LO'].apply(extract_code)

print(f"\n1. CODES EXTRACTED FROM DISB DATA LO FIELD:")
extracted_codes = zone_hl[zone_hl['Extracted_Code'].notna()]['Extracted_Code'].unique()
print(f"   Total unique codes: {len(extracted_codes)}")
print(f"   Sample codes: {sorted(extracted_codes)[:20]}")

print(f"\n2. CODES IN RO MASTER:")
ro_codes = ro_df['Code'].unique()
print(f"   Total unique codes: {len(ro_codes)}")
print(f"   Sample codes: {sorted(ro_codes)[:20]}")

print(f"\n3. MATCHING ANALYSIS:")
extracted_set = set(extracted_codes)
ro_set = set(ro_codes)

matches = extracted_set & ro_set
no_match_disb = extracted_set - ro_set
no_match_ro = ro_set - extracted_set

print(f"   Codes that match between files: {len(matches)}")
print(f"   Sample matches: {sorted(list(matches))[:20]}")

print(f"\n   Codes in Disb but NOT in RO: {len(no_match_disb)}")
print(f"   Sample: {sorted(list(no_match_disb))[:20]}")

print(f"\n   Codes in RO but NOT in Disb: {len(no_match_ro)}")
print(f"   Sample: {sorted(list(no_match_ro))[:20]}")

print(f"\n\n4. CONCLUSION:")
match_pct = (len(matches) / len(extracted_set)) * 100 if len(extracted_set) > 0 else 0
print(f"   Match rate: {match_pct:.1f}%")

if match_pct < 50:
    print(f"   ❌ CODES DON'T MATCH - Need different matching strategy!")
    
    print(f"\n5. EXPLORING LO FIELD FORMAT:")
    print(f"\n   Sample LO values from Disb:")
    for lo_val in zone_hl['LO'].unique()[:10]:
        print(f"     {lo_val}")
    
    print(f"\n   Sample LO User names from RO:")
    for lo_name in ro_df['LO User name'].unique()[:10]:
        print(f"     {lo_name}")
    
    # Check if LO username appears in the LO field name part
    print(f"\n6. NAME-BASED MATCHING ATTEMPT:")
    
    # Extract name part from LO field (after underscore)
    def extract_name_from_lo(lo_value):
        lo_str = str(lo_value).strip()
        parts = lo_str.split("_")
        # Take everything except first part (which is the code)
        if len(parts) > 1:
            return "_".join(parts[1:]).lower().strip()
        return None
    
    zone_hl['LO_Name'] = zone_hl['LO'].apply(extract_name_from_lo)
    
    # Create lowercase versions for comparison
    ro_names_lower = ro_df['LO User name'].str.lower().unique()
    zone_names_lower = zone_hl['LO_Name'].dropna().str.lower().unique()
    
    name_matches = set(zone_names_lower) & set(ro_names_lower)
    print(f"   Name matches between LO field name part and RO LO User name: {len(name_matches)}")
    print(f"   Sample: {list(name_matches)[:10]}")
else:
    print(f"   ✅ CODES MATCH - Current extraction logic should work!")
