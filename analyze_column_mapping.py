import pandas as pd

ref_file = r"c:\Users\Mayank Jain\Downloads\RO Inct - May'26.xlsx"
output_file = r"c:\Users\Mayank Jain\Desktop\sales-ro-payout\backend\output\Payout_Report.xlsx"

ref_df = pd.read_excel(ref_file)
output_df = pd.read_excel(output_file)

print("=" * 120)
print("📋 REFERENCE FILE COLUMNS")
print("=" * 120)
print(f"\nTotal columns: {len(ref_df.columns)}")
print("\nColumn list:")
for i, col in enumerate(ref_df.columns, 1):
    print(f"  {i:2d}. {col}")

print("\n" + "=" * 120)
print("📋 CURRENT OUTPUT FILE COLUMNS")
print("=" * 120)
print(f"\nTotal columns: {len(output_df.columns)}")
print("\nColumn list:")
for i, col in enumerate(output_df.columns, 1):
    print(f"  {i:2d}. {col}")

print("\n" + "=" * 120)
print("🔄 COLUMN MAPPING (Reference → Current)")
print("=" * 120)

mapping = {
    'Code': 'Employee Code',
    'Name': 'Employee Name',
    'DOJ': 'DOJ',
    'Status': 'Status',
    'DOL': 'DOL',
    'LO User name': 'PHP Name',
    'Branch': 'Branch',
    'Region': 'Region',
    'Disbursement Self': 'Self',
    'Disbursement amount (Connector )': 'Connector',
    'Total Disb': 'Overall Disb',
    'Connector of the Total 60%': '^.60%',
    'Incentive Disbursement': 'Total HL Disb',
    'Disb Incentive': 'Payout (₹)',
    'Total FD': 'FD',
    'FD Incentive': 'FD Inc (₹)',
    'Total Incentive': 'Total Inc (₹)',
    'Clawback 20%': 'Clawback (₹)',
    'Grand Incentive Total -Capped Rs-80000/-': 'Final Amount (₹)',
}

print("\nReference Col                           → Current Col                        Status")
print("-" * 120)

for ref_col, curr_col in mapping.items():
    if ref_col in ref_df.columns and curr_col in output_df.columns:
        status = "✅ EXISTS"
    elif ref_col in ref_df.columns:
        status = "❌ MISSING FROM OUTPUT"
    else:
        status = "❓ NOT IN REF"
    
    print(f"{ref_col:40s} → {curr_col:40s} {status}")

print("\n" + "=" * 120)
print("📊 EXTRA COLUMNS IN OUTPUT (not in reference)")
print("=" * 120)

ref_mapping_values = set(mapping.values())
extra_cols = [col for col in output_df.columns if col not in ref_mapping_values]

if extra_cols:
    for col in extra_cols:
        print(f"  - {col}")
else:
    print("  None - all columns mapped!")

print("\n" + "=" * 120)
print("📊 MISSING COLUMNS IN OUTPUT (in reference)")
print("=" * 120)

ref_cols_needed = set(mapping.keys())
output_cols_from_ref = [mapping[col] for col in ref_cols_needed if col in ref_df.columns]
missing_cols = [col for col in output_cols_from_ref if col not in output_df.columns]

if missing_cols:
    for col in missing_cols:
        print(f"  - {col}")
else:
    print("  None - all reference columns in output!")
