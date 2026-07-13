import sys, glob, os, pandas as pd
sys.path.insert(0,'.')

from services.ro_reader import load_ro
from services.disb_reader import load_disb  
from services.policy_reader import load_policy
from services.payout_engine import calculate_payout

ro_f = sorted(glob.glob('input/ro_*.xlsx'), key=os.path.getmtime)[-1]
disb_f = sorted(glob.glob('input/disb_*.xlsx'), key=os.path.getmtime)[-1]
pol_f = sorted(glob.glob('input/Policy*.xlsx'), key=os.path.getmtime)[-1]

ro_df = load_ro(ro_f)
disb_df = load_disb(disb_f)
pol_df = load_policy(pol_f)

result = calculate_payout(ro_df, disb_df, pol_f, '31-May-2026')

print('PAYOUT CALCULATION DEBUG')
print('='*80)
print()

payout_col = 'Payout (₹)'
print('Code 48 in calculation result:')
code48 = result[result['Employee Code']==48].iloc[0]
print(f'  Employee Code: {code48["Employee Code"]}')
print(f'  Self (rupees): {code48["Self"]:.0f}')
print(f'  Overall Disb (rupees): {code48["Overall Disb"]:.0f}')
print(f'  Overall Disb (lakhs): {code48["Overall Disb"]/100000:.2f}')
print(f'  MOB: {code48["MOB"]}')
print(f'  MOB Category: {code48["MOB Category"]}')
print(f'  Payout value: {code48[payout_col]}')
print()

# Check if policy has matching slab
policy_df = pol_df
print('Policy slabs:')
print(policy_df.to_string())
