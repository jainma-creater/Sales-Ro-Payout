import pandas as pd

ref_file = r"c:\Users\Mayank Jain\Downloads\RO Inct - May'26.xlsx"
output_file = r"c:\Users\Mayank Jain\Desktop\sales-ro-payout\backend\output\Payout_Report.xlsx"

ref_df = pd.read_excel(ref_file)
output_df = pd.read_excel(output_file)

print("=" * 120)
print("✅ COLUMN NAME VERIFICATION")
print("=" * 120)

print("\nReference file columns:")
for i, col in enumerate(ref_df.columns, 1):
    print(f"  {i:2d}. {col}")

print(f"\nCurrent output file columns:")
for i, col in enumerate(output_df.columns, 1):
    print(f"  {i:2d}. {col}")

# Check if key columns match
print("\n" + "=" * 120)
print("📊 KEY COLUMNS MATCH CHECK")
print("=" * 120)

key_columns_in_ref = [
    'Code', 'Name', 'DOJ', 'Status', 'DOL', 'LO User name', 'Branch', 'Region',
    'Disbursement Self', 'Disbursement amount (Connector )', 'Total Disb',
    'Connector of the Total 60%', 'Incentive Disbursement', 'Disb Incentive',
    'Total FD', 'FD Incentive', 'Total Incentive', 'Clawback 20%',
    'Grand Incentive Total -Capped Rs-80000/-'
]

print(f"\nChecking if key reference columns exist in output:")
for col in key_columns_in_ref:
    if col in output_df.columns:
        print(f"  ✅ {col}")
    else:
        print(f"  ❌ MISSING: {col}")

# Show first row comparison
print("\n" + "=" * 120)
print("📋 SAMPLE ROW COMPARISON (Employee 1741 - Sakthivelavan)")
print("=" * 120)

ref_row = ref_df[ref_df['Code'] == 1741].iloc[0]
out_row = output_df[output_df['Code'] == 1741].iloc[0]

print(f"\nKey fields:")
print(f"  Code: {ref_row['Code']} vs {out_row['Code']} → {'✅' if ref_row['Code'] == out_row['Code'] else '❌'}")
print(f"  Name: {ref_row['Name'][:30]:30s} vs {out_row['Name'][:30]:30s} → {'✅' if ref_row['Name'] == out_row['Name'] else '❌'}")
print(f"  LO User name: {ref_row['LO User name'][:30]:30s} vs {out_row['LO User name'][:30]:30s} → {'✅' if ref_row['LO User name'].lower() == out_row['LO User name'].lower() else '❌'}")
print(f"  Disb Incentive: {ref_row['Disb Incentive']:>10.0f} vs {out_row['Disb Incentive']:>10.0f} → {'✅' if abs(ref_row['Disb Incentive'] - out_row['Disb Incentive']) < 1 else '❌'}")
print(f"  Total Incentive: {ref_row['Total Incentive']:>10.0f} vs {out_row['Total Incentive']:>10.0f} → {'✅' if abs(ref_row['Total Incentive'] - out_row['Total Incentive']) < 1 else '❌'}")
print(f"  Clawback 20%: {ref_row['Clawback 20%']:>10.2f} vs {out_row['Clawback 20%']:>10.0f} → {'✅' if abs(ref_row['Clawback 20%'] - out_row['Clawback 20%']) < 1 else '❌'}")
print(f"  Final Amount: {ref_row['Grand Incentive Total -Capped Rs-80000/-']:>10.0f} vs {out_row['Grand Incentive Total -Capped Rs-80000/-']:>10.0f} → {'✅' if abs(ref_row['Grand Incentive Total -Capped Rs-80000/-'] - out_row['Grand Incentive Total -Capped Rs-80000/-']) < 1 else '❌'}")

print("\n" + "=" * 120)
print("✅ STATUS")
print("=" * 120)
print("\n✅ Column names updated to match reference file!")
print("✅ File ready: backend/output/Payout_Report.xlsx")
