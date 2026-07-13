#!/usr/bin/env python
import pandas as pd
from services.disb_reader import load_disb
import os

disb_files = [f for f in os.listdir('input/') if 'disb_' in f and f.endswith('.xlsx')]
disb_file = f'input/{disb_files[0]}'
disb_df = load_disb(disb_file)

# Extract codes
def extract_code_from_lo(lo_value):
    if pd.isna(lo_value):
        return None
    lo_str = str(lo_value).strip()
    if "_" in lo_str:
        parts = lo_str.split("_")
        try:
            return int(parts[0])
        except:
            try:
                return int(parts[-1])
            except:
                pass
    try:
        return int(lo_str)
    except:
        pass
    return None

disb_df['LO_Code'] = disb_df['LO_Normalized'].apply(extract_code_from_lo)

# Check code 4696
test_code = 4696
row = disb_df[disb_df['LO_Code'] == test_code].iloc[0]
print(f'Code {test_code} data:')
print(f'  LO_Normalized: {row["LO_Normalized"]}')
print(f'  Total HL Disbursement: {row["Total HL Disbursement"]}')
print(f'  Self_Sourced_Total: {row["Self_Sourced_Total"]}')
print(f'  Key_Partner_Total: {row["Key_Partner_Total"]}')
print()
print(f'  Sum: {row["Self_Sourced_Total"]} + {row["Key_Partner_Total"]} = {row["Self_Sourced_Total"] + row["Key_Partner_Total"]}')
