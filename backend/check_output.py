#!/usr/bin/env python
import sys
from pathlib import Path
sys.path.insert(0, str(Path.cwd()))

from services.ro_reader import load_ro
from services.disb_reader import load_disb
from services.policy_reader import load_policy
from services.payout_engine import calculate_payout
import os

# Get files
ro_files = [f for f in os.listdir('input') if 'ro_' in f and f.endswith('.xlsx')]
disb_files = [f for f in os.listdir('input') if 'disb_' in f and f.endswith('.xlsx')]
policy_files = [f for f in os.listdir('input') if 'polic' in f.lower() and f.endswith('.xlsx')]

if ro_files and disb_files and policy_files:
    ro_df = load_ro(f'input/{ro_files[0]}')
    disb_df = load_disb(f'input/{disb_files[0]}')
    policy_df = load_policy(f'input/{policy_files[0]}')
    
    payout_df = calculate_payout(ro_df, disb_df, policy_df, '08-Jul-2026')
    
    # Show column names
    print('Output columns:')
    for i, col in enumerate(payout_df.columns):
        print(f'  {i+1}. {col}')
    
    # Find rows with data
    print()
    with_disb = payout_df[payout_df['Overall Disb'] > 0]
    print(f'Rows with Overall Disb > 0: {len(with_disb)}')
    
    if len(with_disb) > 0:
        print()
        print('Sample row with disbursement data:')
        row = with_disb.iloc[0]
        print(f'  Employee Code: {row["Employee Code"]}')
        print(f'  Employee Name: {row["Employee Name"]}')
        print(f'  Self: {row["Self"]}')
        print(f'  Connector: {row["Connector"]}')
        print(f'  Overall Disb: {row["Overall Disb"]}')
        print(f'  ^.60%: {row["^.60%"]}')
        print(f'  Total HL Disb: {row.get("Total HL Disb", "N/A")}')
        print(f'  Payout: {row["Payout"]}')
    
    # Check Total HL Disb column
    if "Total HL Disb (L)" in payout_df.columns:
        print(f'\nFound "Total HL Disb (L)" column')
    if "Total HL Disb" in payout_df.columns:
        print(f'Found "Total HL Disb" column')
