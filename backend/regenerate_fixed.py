import pandas as pd
from services.ro_reader import load_ro
from services.disb_reader import load_disb
from services.policy_reader import load_policy
from services.payout_engine import calculate_payout
from services.excel_export import export_payout_report

# File paths
ro_path = 'input/RO -Mayank.xlsx'
policy_path = 'input/Policy - Sales RO.xlsx'
disb_path = 'input/Disb Data - May\'26 System.xlsx'
reference_date = '30-Jul-2026'

print('Regenerating report with FIXED number format...')
print('='*70)

# Load data
ro_df = load_ro(ro_path)
policy_df = load_policy(policy_path)
disb_df = load_disb(disb_path)

# Calculate payout
payout_df = calculate_payout(ro_df, disb_df, policy_df, reference_date)

# Export to Excel (with FIXED format now)
output_path = export_payout_report(payout_df)

print(f'✅ Report generated: {output_path}')
print()

# Verify
df = pd.read_excel(output_path)
print('VERIFICATION:')
print(f'  Total Employees: {len(df)}')
print(f'  Employees with Payouts: {(df["Payout (₹)"] > 0).sum()}')
print(f'  Total Payout: ₹{df["Payout (₹)"].sum():,.0f}')
print()
print('TOP 5 PAYOUTS:')
for idx, (i, row) in enumerate(df.nlargest(5, 'Payout (₹)').iterrows(), 1):
    print(f'{idx}. {row["LO Name"][:25]:25} - ₹{row["Payout (₹)"]:.0f}')
