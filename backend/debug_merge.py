#!/usr/bin/env python
"""Debug script to check merge results"""

import sys
from pathlib import Path
import os
import pandas as pd

sys.path.insert(0, str(Path(__file__).parent))

from services.ro_reader import load_ro
from services.disb_reader import load_disb

print("="*70)
print("DEBUG: MERGE RESULTS")
print("="*70)

try:
    # Find files
    ro_files = [f for f in os.listdir('input') if 'ro_' in f and f.endswith('.xlsx')]
    disb_files = [f for f in os.listdir('input') if 'disb_' in f and f.endswith('.xlsx')]
    
    ro_file = f'input/{ro_files[0]}'
    disb_file = f'input/{disb_files[0]}'
    
    # Load data
    ro_df = load_ro(ro_file)
    disb_df = load_disb(disb_file)
    
    print(f"\n📋 Before Merge:")
    print(f"  RO: {len(ro_df)} rows")
    print(f"  Disb: {len(disb_df)} rows")
    
    # Replicate merge logic
    disb_df_copy = disb_df.copy()
    ro_df_copy = ro_df.copy()
    
    # Extract Code from LO field using improved logic for multiple formats
    def extract_code_from_lo(lo_value):
        """Extract code from LO field handling multiple formats"""
        if pd.isna(lo_value):
            return None
        
        lo_str = str(lo_value).strip()
        
        # Format 1: code_name (e.g., "2924_prashanthgurindapalli")
        if "_" in lo_str:
            parts = lo_str.split("_")
            # Try first part
            try:
                return int(parts[0])
            except:
                # Try last part (name_code format)
                try:
                    return int(parts[-1])
                except:
                    pass
        
        # Format 2: pure code (e.g., "2924")
        try:
            return int(lo_str)
        except:
            pass
        
        return None
    
    disb_df_copy["LO_Code"] = disb_df_copy["LO_Normalized"].apply(extract_code_from_lo)
    ro_df_copy["Code_numeric"] = pd.to_numeric(ro_df_copy["Code"], errors='coerce')
    
    print(f"\n📋 Extract Codes:")
    print(f"  Disb LO_Code dtype: {disb_df_copy['LO_Code'].dtype}")
    print(f"  RO Code_numeric dtype: {ro_df_copy['Code_numeric'].dtype}")
    
    # Perform merge
    result_df = pd.merge(
        ro_df_copy,
        disb_df_copy[["LO_Code", "LO_Normalized", "Total HL Disbursement", "Self_Sourced_Total", "Key_Partner_Total"]],
        left_on="Code_numeric",
        right_on="LO_Code",
        how="left"
    )
    
    print(f"\n📋 After Merge:")
    print(f"  Result: {len(result_df)} rows")
    print(f"  With disb data: {(result_df['Total HL Disbursement'] > 0).sum()}")
    print(f"  With NaN disb: {result_df['Total HL Disbursement'].isna().sum()}")
    
    print(f"\n📋 Sample Results (with disb data):")
    matched = result_df[result_df['Total HL Disbursement'] > 0].head(5)
    if len(matched) > 0:
        for idx, row in matched.iterrows():
            print(f"  Code: {row['Code']}, Total HL: {row['Total HL Disbursement']:.2f}, Self: {row.get('Self_Sourced_Total', 'N/A')}")
    else:
        print(f"  No matches with disb data!")
        
        # Check for any matches at all
        print(f"\n  Checking merge keys:")
        print(f"  LO_Code not null: {disb_df_copy['LO_Code'].notna().sum()}")
        print(f"  Code_numeric not null: {ro_df_copy['Code_numeric'].notna().sum()}")
        
        # Show which codes should match
        disb_codes = set(disb_df_copy['LO_Code'].dropna().values)
        ro_codes = set(ro_df_copy['Code_numeric'].dropna().values)
        matches = disb_codes.intersection(ro_codes)
        print(f"  Expected matches: {len(matches)}")
        
        if matches:
            # Check if a specific match worked
            test_code = sorted(list(matches))[0]
            print(f"\n  Test merge on code: {test_code}")
            ro_rows = ro_df_copy[ro_df_copy['Code_numeric'] == test_code]
            disb_rows = disb_df_copy[disb_df_copy['LO_Code'] == test_code]
            print(f"    RO rows: {len(ro_rows)}")
            print(f"    Disb rows: {len(disb_rows)}")
            if len(ro_rows) > 0 and len(disb_rows) > 0:
                print(f"    RO Code: {ro_rows.iloc[0]['Code']}")
                print(f"    Disb Total: {disb_rows.iloc[0]['Total HL Disbursement']:.2f}")

except Exception as e:
    print(f"\n✗ Error: {e}")
    import traceback
    traceback.print_exc()
