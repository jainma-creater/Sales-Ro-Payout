import pandas as pd

# Load both files
disb_path = "Disb Data - May'26 System.xlsx"
ro_path = "RO -Mayank.xlsx"

# Read original data
disb_df = pd.read_excel(disb_path, sheet_name="Main Data")
disb_df.columns = [str(col).strip() for col in disb_df.columns]

# Filter HL Zone
zone_hl = disb_df[disb_df['ZONE'].astype(str).str.contains('HL', case=False, na=False)].copy()

# Read RO Master
ro_df = pd.read_excel(ro_path, sheet_name=0)
ro_df.columns = [str(col).strip() for col in ro_df.columns]

print("="*80)
print("DISB DATA COLUMNS ANALYSIS")
print("="*80)
print(f"Total columns: {len(disb_df.columns)}")
print(f"\nAll column names:")
for i, col in enumerate(disb_df.columns, 1):
    print(f"  {i:2d}. {col}")

print("\n\n" + "="*80)
print("RO MASTER COLUMNS ANALYSIS")
print("="*80)
print(f"Total columns: {len(ro_df.columns)}")
print(f"\nAll column names:")
for i, col in enumerate(ro_df.columns, 1):
    print(f"  {i:2d}. {col}")

print("\n\n" + "="*80)
print("SAMPLE DATA COMPARISON")
print("="*80)

print("\nDisb Data sample (first HL record):")
print(zone_hl[['LO', 'APPLICANT NAME', 'Total Disb lka']].iloc[0])

print("\nRO Master sample (first record):")
print(ro_df[['Code', 'Name', 'DOJ']].iloc[0])

print("\n\n" + "="*80)
print("KEY QUESTION: HOW TO MATCH?")
print("="*80)
print("""
Disb Data has: 
  - LO field (like "4327_sagarpal", "3544_hameedshaik")
  - APPLICANT NAME field
  - Other columns?

RO Master has:
  - Code field (like 48, 222, 471)
  - Name field (employee names)
  - LO User name field (like "rajeshk", "nirmals")
  - Other columns?

MATCHING OPTIONS:
1. Match by Name (APPLICANT NAME from Disb vs Name from RO)
2. Match by Employee Code extracted from LO vs Code in RO
3. Match by LO User name from RO vs LO field from Disb
4. Check if there's a hidden code field in original data
""")

# Check if APPLICANT NAME can help
print("\n\n" + "="*80)
print("MATCHING POSSIBILITY 1: BY NAME")
print("="*80)

print(f"\nRO Master Names (first 5):")
print(ro_df['Name'].head().tolist())

print(f"\nDisb Data APPLICANT NAMEs (first 5 unique HL Zone):")
print(zone_hl['APPLICANT NAME'].drop_duplicates().head().tolist())

# Check if we have any common names
common_names = set(ro_df['Name'].str.upper()) & set(zone_hl['APPLICANT NAME'].str.upper())
print(f"\nCommon names between RO and Disb: {len(common_names)}")
if len(common_names) > 0:
    print(f"Sample: {list(common_names)[:5]}")
