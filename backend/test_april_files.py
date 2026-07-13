#!/usr/bin/env python
"""Test April files specifically"""

import sys
from pathlib import Path

# Add services to path
sys.path.insert(0, str(Path(__file__).parent))

from utils.validator import find_ro_sheet, validate_disbursement_file

# Test April RO file
print('='*60)
print('Testing April RO File')
print('='*60)
try:
    sheet_name, df = find_ro_sheet('input/ro_1783506237.521989.xlsx')
    print(f'✓ Found sheet: {sheet_name}')
    print(f'✓ Columns: {list(df.columns)}')
    print(f'✓ Shape: {df.shape}')
    if not df.empty:
        print(f'✓ First row sample:')
        for col in df.columns[:3]:
            print(f'    {col}: {df.iloc[0][col]}')
except Exception as e:
    print(f'✗ Error: {e}')

# Test April Disbursement file
print()
print('='*60)
print('Testing April Disbursement File')
print('='*60)
try:
    sheet_name = validate_disbursement_file('input/Disbursement dashboard-April 26 System.xlsx')
    print(f'✓ Found sheet: {sheet_name}')
except Exception as e:
    print(f'✗ Error: {e}')
