#!/usr/bin/env python
"""Debug script to check RO and Disb data matching"""

import sys
from pathlib import Path
import os
import pandas as pd

sys.path.insert(0, str(Path(__file__).parent))

from services.ro_reader import load_ro
from services.disb_reader import load_disb

print("="*70)
print("DEBUG: RO AND DISBURSEMENT DATA MATCHING")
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
    
    print(f"\n📋 Loading RO File: {ro_files[0]}")
    ro_df = load_ro(ro_file)
    print(f"✓ RO loaded: {len(ro_df)} rows")
    
    print(f"\n📋 RO Sample Data:")
    print(f"  Columns: {list(ro_df.columns)}")
    print(f"  Code column (first 10 values):")
    print(f"  {list(ro_df['Code'].head(10).values)}")
    
    print(f"\n📋 Loading Disbursement File: {disb_files[0]}")
    disb_df = load_disb(disb_file)
    print(f"✓ Disb loaded: {len(disb_df)} rows")
    
    print(f"\n📋 Disbursement Sample Data:")
    print(f"  Columns: {list(disb_df.columns)}")
    print(f"  LO_Normalized column (first 10 values):")
    for i, val in enumerate(disb_df['LO_Normalized'].head(10).values):
        print(f"    {i}: {val}")
    
    # Try to extract codes
    print(f"\n📋 Extracted Codes from Disb:")
    disb_df['LO_Code'] = disb_df['LO_Normalized'].str.split('_').str[0]
    print(f"  Extracted codes (first 10 values):")
    for i, val in enumerate(disb_df['LO_Code'].head(10).values):
        print(f"    {i}: {val}")
    
    # Convert to numeric
    disb_df['LO_Code_numeric'] = pd.to_numeric(disb_df['LO_Code'], errors='coerce')
    print(f"\n📋 Numeric Codes from Disb:")
    print(f"  {list(disb_df['LO_Code_numeric'].head(10).values)}")
    
    # Convert RO codes to numeric
    ro_df['Code_numeric'] = pd.to_numeric(ro_df['Code'], errors='coerce')
    print(f"\n📋 Numeric RO Codes:")
    print(f"  {list(ro_df['Code_numeric'].head(10).values)}")
    
    # Check for matches
    print(f"\n📋 Finding Matches:")
    disb_codes = set(disb_df['LO_Code_numeric'].dropna().astype(int).unique())
    ro_codes = set(ro_df['Code_numeric'].dropna().astype(int).unique())
    
    matches = disb_codes.intersection(ro_codes)
    print(f"  Disb codes: {len(disb_codes)} unique")
    print(f"  RO codes: {len(ro_codes)} unique")
    print(f"  Matching codes: {len(matches)}")
    
    if matches:
        print(f"\n  Sample matches: {sorted(list(matches))[:10]}")
    
    if disb_codes and not matches:
        print(f"\n  ⚠️ No matches found!")
        print(f"  Disb sample codes: {sorted(list(disb_codes))[:10]}")
        print(f"  RO sample codes: {sorted(list(ro_codes))[:10]}")

except Exception as e:
    print(f"\n✗ Error: {e}")
    import traceback
    traceback.print_exc()
