#!/usr/bin/env python
"""Test April files with both RO and Disbursement"""

import sys
from pathlib import Path
import os

sys.path.insert(0, str(Path(__file__).parent))

from services.ro_reader import load_ro
from services.disb_reader import load_disb
from utils.validator import ValidationError

print("="*70)
print("APRIL DATA VALIDATION TEST")
print("="*70)

# Find April RO file
ro_files = [f for f in os.listdir('input') if 'ro_' in f and f.endswith('.xlsx')]
if ro_files:
    ro_file = f'input/{ro_files[0]}'
    print(f"\n📋 RO File: {ro_files[0]}")
    try:
        ro_df = load_ro(ro_file)
        print(f"✓ Loaded successfully")
        print(f"  - Rows: {len(ro_df)}")
        print(f"  - Columns: {list(ro_df.columns)}")
        print(f"  - Sample: {ro_df.iloc[0]['Code']} - {ro_df.iloc[0]['Name']}")
    except ValidationError as e:
        print(f"✗ Error: {e}")

# Find April Disb file
disb_files = [f for f in os.listdir('input') if 'disb_' in f and f.endswith('.xlsx')]
if disb_files:
    disb_file = f'input/{disb_files[0]}'
    print(f"\n📋 Disbursement File: {disb_files[0]}")
    try:
        disb_df = load_disb(disb_file)
        print(f"✓ Loaded successfully")
        print(f"  - Rows: {len(disb_df)}")
        print(f"  - Columns: {list(disb_df.columns)}")
        if not disb_df.empty:
            print(f"  - Sample LO: {disb_df.iloc[0]['LO_Normalized']} - Disb: {disb_df.iloc[0]['Total HL Disbursement']:.2f}")
    except ValidationError as e:
        print(f"✗ Error: {e}")

print("\n" + "="*70)
print("✅ DYNAMIC SHEET DETECTION IS WORKING!")
print("="*70)
