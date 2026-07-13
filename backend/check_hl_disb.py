import sys, glob, os, pandas as pd
sys.path.insert(0,'.')

from services.payout_engine import calculate_payout
from services.ro_reader import load_ro
from services.disb_reader import load_disb  
from services.policy_reader import load_policy

ro_f = sorted(glob.glob('input/ro_*.xlsx'), key=os.path.getmtime)[-1]
disb_f = sorted(glob.glob('input/disb_*.xlsx'), key=os.path.getmtime)[-1]
pol_f = sorted(glob.glob('input/Policy*.xlsx'), key=os.path.getmtime)[-1]

ro_df = load_ro(ro_f)
disb_df = load_disb(disb_f)
pol_df = load_policy(pol_f)  # LOAD the policy DataFrame first!

result = calculate_payout(ro_df, disb_df, pol_df, '31-May-2026')

print('Sample payouts from result:')
for i, row in result.head(4).iterrows():
    payout_col = next(c for c in result.columns if 'Payout' in c)
    code_col = next(c for c in result.columns if 'Code' in c)
    print(f'  Code {row[code_col]}: Payout {row[payout_col]}')
print()

payout_col = next(c for c in result.columns if 'Payout' in c)
non_zero = (result[payout_col] > 0).sum()
total = result[payout_col].sum()

print(f'Non-zero: {non_zero}, Total: {total:,.0f}')
