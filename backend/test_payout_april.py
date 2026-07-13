#!/usr/bin/env python
"""Test complete April data processing with payout calculation"""

import sys
from pathlib import Path
import os

sys.path.insert(0, str(Path(__file__).parent))

from services.ro_reader import load_ro
from services.disb_reader import load_disb
from services.policy_reader import load_policy
from services.payout_engine import calculate_payout
from utils.validator import ValidationError

print("="*70)
print("APRIL DATA PAYOUT CALCULATION TEST")
print("="*70)

try:
    # Find April RO file
    ro_files = [f for f in os.listdir('input') if 'ro_' in f and f.endswith('.xlsx')]
    if not ro_files:
        raise Exception("No RO file found")
    ro_file = f'input/{ro_files[0]}'
    
    # Find April Disb file
    disb_files = [f for f in os.listdir('input') if 'disb_' in f and f.endswith('.xlsx')]
    if not disb_files:
        raise Exception("No Disbursement file found")
    disb_file = f'input/{disb_files[0]}'
    
    # Policy file (should exist)
    policy_files = [f for f in os.listdir('input') if 'polic' in f.lower() and f.endswith('.xlsx')]
    if not policy_files:
        raise Exception("No Policy file found")
    policy_file = f'input/{policy_files[0]}'
    
    print(f"\n📋 Loading RO File: {ro_files[0]}")
    ro_df = load_ro(ro_file)
    print(f"✓ RO loaded: {len(ro_df)} rows")
    print(f"  Columns: {list(ro_df.columns)}")
    
    print(f"\n📋 Loading Disbursement File: {disb_files[0]}")
    disb_df = load_disb(disb_file)
    print(f"✓ Disb loaded: {len(disb_df)} rows")
    print(f"  Columns: {list(disb_df.columns)}")
    
    print(f"\n📋 Loading Policy File: {policy_files[0]}")
    policy_df = load_policy(policy_file)
    print(f"✓ Policy loaded: {len(policy_df)} rows")
    
    print(f"\n📋 Calculating Payout...")
    payout_df = calculate_payout(ro_df, disb_df, policy_df, "08-Jul-2026")
    print(f"✓ Payout calculated: {len(payout_df)} rows")
    print(f"  Columns: {list(payout_df.columns)[:10]}...")
    
    if not payout_df.empty:
        print(f"\n✓ Sample row:")
        row = payout_df.iloc[0]
        code_col = "Employee Code" if "Employee Code" in payout_df.columns else "Code"
        name_col = "Employee Name" if "Employee Name" in payout_df.columns else "Name"
        print(f"  Code: {row[code_col]}")
        print(f"  Name: {row[name_col]}")
        print(f"  PHP Name: {row['PHP Name']}")
        print(f"  Payout: {row['Payout']:.2f}")
    
    print("\n" + "="*70)
    print("✅ APRIL DATA PROCESSED SUCCESSFULLY!")
    print("="*70)
    
except ValidationError as e:
    print(f"\n✗ Validation Error: {e}")
except Exception as e:
    print(f"\n✗ Error: {e}")
    import traceback
    traceback.print_exc()
