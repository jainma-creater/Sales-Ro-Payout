import sys, glob, os, pandas as pd
sys.path.insert(0,'.')

from services.payout_engine import calculate_payout
from services.ro_reader import load_ro
from services.disb_reader import load_disb  
from services.policy_reader import load_policy
from services.excel_export import export_payout_report

ro_f = sorted(glob.glob('input/ro_*.xlsx'), key=os.path.getmtime)[-1]
disb_f = sorted(glob.glob('input/disb_*.xlsx'), key=os.path.getmtime)[-1]
pol_f = sorted(glob.glob('input/Policy*.xlsx'), key=os.path.getmtime)[-1]

ro_df = load_ro(ro_f)
disb_df = load_disb(disb_f)
pol_df = load_policy(pol_f)

result = calculate_payout(ro_df, disb_df, pol_df, '31-May-2026')
out = export_payout_report(result)

df_out = pd.read_excel(out)

print('FULL PIPELINE TEST')
print('='*60)
print()
print('Sample rows (first 4):')
print(df_out[['Code', 'Name', 'Disbursement Self', 'Disb Incentive']].head(4).to_string())
print()

non_zero = (df_out['Disb Incentive'] > 0).sum()
total = df_out['Disb Incentive'].sum()

print(f'Non-zero payouts: {non_zero}')
print(f'Total payout: {total:,.0f}')
print()

print('Sample values in export:')
print(f'  Disbursement Self (row 1): {df_out["Disbursement Self"].iloc[0]}')
print(f'  Disb Incentive (row 1): {df_out["Disb Incentive"].iloc[0]}')
