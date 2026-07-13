import sys, glob, os, pandas as pd
sys.path.insert(0,'.')

from services.payout_engine import calculate_payout
from services.ro_reader import load_ro
from services.disb_reader import load_disb  
from services.policy_reader import load_policy, get_policy_rate

ro_f = sorted(glob.glob('input/ro_*.xlsx'), key=os.path.getmtime)[-1]
disb_f = sorted(glob.glob('input/disb_*.xlsx'), key=os.path.getmtime)[-1]
pol_f = sorted(glob.glob('input/Policy*.xlsx'), key=os.path.getmtime)[-1]

ro_df = load_ro(ro_f)
disb_df = load_disb(disb_f)
pol_df = load_policy(pol_f)

result = calculate_payout(ro_df, disb_df, pol_f, '31-May-2026')

code48 = result[result['Employee Code']==48].iloc[0]
print('Payout Calculation for Code 48:')
print('='*60)

total_hl = code48['Total HL Disb']
overall = code48['Overall Disb']
mob_cat = code48['MOB Category']

print(f'Total HL Disb: {total_hl} rupees')
print(f'Overall Disb: {overall} rupees = {overall/100000} lakhs')
print(f'MOB Category: {mob_cat}')
print()

rate = get_policy_rate(overall, mob_cat, pol_df)
print(f'Policy rate from {overall/100000} lakhs with {mob_cat}: {rate}')
print()

payout_col_name = next((c for c in result.columns if 'Payout' in c), None)
expected_payout = total_hl * rate
actual_payout = code48[payout_col_name]

print(f'Expected payout: {total_hl} * {rate} = {expected_payout} rupees')
print(f'Actual payout: {actual_payout}')
