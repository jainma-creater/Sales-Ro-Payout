#!/usr/bin/env python
"""Debug full payout calculation"""

import sys
from pathlib import Path
import os
import pandas as pd

sys.path.insert(0, str(Path(__file__).parent))

from services.ro_reader import load_ro
from services.disb_reader import load_disb
from services.policy_reader import load_policy
from services.payout_engine import calculate_payout

print("="*70)
print("DEBUG: FULL PAYOUT CALCULATION")
print("="*70)

try:
    # Find files
    ro_files = [f for f in os.listdir('input') if 'ro_' in f and f.endswith('.xlsx')]
    disb_files = [f for f in os.listdir('input') if 'disb_' in f and f.endswith('.xlsx')]
    policy_files = [f for f in os.listdir('input') if 'polic' in f.lower() and f.endswith('.xlsx')]
    
    ro_file = f'input/{ro_files[0]}'
    disb_file = f'input/{disb_files[0]}'
    policy_file = f'input/{policy_files[0]}'
    
    # Load data
    print(f"\n📋 Loading RO: {ro_files[0]}")
    ro_df = load_ro(ro_file)
    print(f"✓ Loaded {len(ro_df)} rows")
    
    print(f"\n📋 Loading Disb: {disb_files[0]}")
    disb_df = load_disb(disb_file)
    print(f"✓ Loaded {len(disb_df)} rows")
    
    print(f"\n📋 Loading Policy: {policy_files[0]}")
    policy_df = load_policy(policy_file)
    print(f"✓ Loaded {len(policy_df)} rows")
    
    # Calculate payout
    print(f"\n📋 Calculating Payout...")
    payout_df = calculate_payout(ro_df, disb_df, policy_df, "08-Jul-2026")
    print(f"✓ Calculated for {len(payout_df)} rows")
    
    # Show sample results
    print(f"\n📋 Sample Results (first 10 rows):")
    print(f"  Columns: {list(payout_df.columns)[:15]}")
    print()
    print(payout_df[['Employee Code', 'Employee Name', 'Self', 'Connector', 'Overall Disb', 'Payout']].head(10))
    
    # Check code 4696
    code_4696 = payout_df[payout_df['Employee Code'] == '4696']
    if len(code_4696) > 0:
        row = code_4696.iloc[0]
        print(f"\n📋 Code 4696 Details:")
        print(f"  Name: {row.get('Employee Name', 'N/A')}")
        print(f"  Self: {row.get('Self', 0)}")
        print(f"  Connector: {row.get('Connector', 0)}")
        print(f"  Overall Disb: {row.get('Overall Disb', 0)}")
        print(f"  ^.60%: {row.get('^.60%', 0)}")
        print(f"  Total HL Disb (L): {row.get('Total HL Disb', 0)}")
        print(f"  Payout: {row.get('Payout', 0)}")
    
    # Show rows with non-zero payout
    nonzero_payout = payout_df[payout_df['Payout'] > 0]
    print(f"\n📋 Payout Statistics:")
    print(f"  Total rows: {len(payout_df)}")
    print(f"  With payout > 0: {len(nonzero_payout)}")
    print(f"  Sum of payouts: {payout_df['Payout'].sum():.2f}")
    
except Exception as e:
    print(f"\n✗ Error: {e}")
    import traceback
    traceback.print_exc()
