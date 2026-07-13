import pandas as pd
from datetime import datetime
from services.ro_reader import load_ro
from services.disb_reader import load_disb
from services.policy_reader import load_policy
from services.payout_engine import calculate_payout
from services.excel_export import export_payout_report

reference_date = '2026-07-30'
ref_date_obj = datetime.strptime(reference_date, '%Y-%m-%d')
ref_date_str = ref_date_obj.strftime('%d-%b-%Y')

print(f"Reference date: {ref_date_str}")

ro_df = load_ro('input/RO -Mayank.xlsx')
policy_df = load_policy('input/Policy - Sales RO.xlsx')
disb_df = load_disb('input/Disb Data - May\'26 System.xlsx')

print("Data loaded. Calculating payout...")
payout_df = calculate_payout(ro_df, disb_df, policy_df, ref_date_str)

print("\nBefore export:")
print(f"Total payout: {payout_df['Payout'].sum():.2f} Lakh")
print(f"Non-zero payouts: {(payout_df['Payout'] > 0).sum()}")
print(f"Payout column sample:\n{payout_df['Payout'].head(20)}")

# Export
output_path = export_payout_report(payout_df)
print(f"\nExported to: {output_path}")

# Verify
df_check = pd.read_excel(output_path)
print("\nAfter export:")
print(f"Total payout: {df_check['Payout'].sum():.2f} Lakh")
print(f"Non-zero payouts: {(df_check['Payout'] > 0).sum()}")
print(f"\nTop 10 payouts:")
print(df_check.nlargest(10, 'Payout')[['LO Code', 'LO Name', 'Total HL Disb (Lakh)', 'Payout']])
