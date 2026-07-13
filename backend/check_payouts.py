#!/usr/bin/env python
import sys
from pathlib import Path
sys.path.insert(0, str(Path.cwd()))

from services.ro_reader import load_ro
from services.disb_reader import load_disb
from services.policy_reader import load_policy
from services.payout_engine import calculate_payout
import os

ro_files = [f for f in os.listdir('input') if 'ro_' in f and f.endswith('.xlsx')]
disb_files = [f for f in os.listdir('input') if 'disb_' in f and f.endswith('.xlsx')]
policy_files = [f for f in os.listdir('input') if 'polic' in f.lower() and f.endswith('.xlsx')]

ro_df = load_ro(f'input/{ro_files[0]}')
disb_df = load_disb(f'input/{disb_files[0]}')
policy_df = load_policy(f'input/{policy_files[0]}')

print("Calculating payouts...")
payout_df = calculate_payout(ro_df, disb_df, policy_df, '08-Jul-2026')

# Find rows with payout > 0
nonzero = payout_df[payout_df['Payout'] > 0]
print(f'Total rows: {len(payout_df)}')
print(f'Rows with Payout > 0: {len(nonzero)}')
print(f'Sum of payouts: {payout_df["Payout"].sum():.2f}')
print()
if len(nonzero) > 0:
    print('Sample rows with non-zero payout:')
    cols = ['Employee Code', 'Employee Name', 'Overall Disb', 'MOB Category', 'Payout']
    print(nonzero[cols].head(10))
else:
    print('NO ROWS WITH PAYOUT > 0!')
