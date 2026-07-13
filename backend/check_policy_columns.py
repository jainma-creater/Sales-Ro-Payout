#!/usr/bin/env python
from services.policy_reader import load_policy
import os

policy_files = [f for f in os.listdir('input') if 'polic' in f.lower() and f.endswith('.xlsx')]
policy_df = load_policy(f'input/{policy_files[0]}')

print('Policy DataFrame:')
print(policy_df)
print()
print('Column names:', list(policy_df.columns))
print()
print('Column dtypes:')
for col in policy_df.columns:
    print(f'  {repr(col)}: {policy_df[col].dtype}')
print()
print('Trying to access >3 MOB column:')
gt3_col = '>3 MOB'
if gt3_col in policy_df.columns:
    print(f'  Column exists: {policy_df[gt3_col].tolist()}')
else:
    print(f'  Column NOT found!')
    print(f'  Columns: {policy_df.columns.tolist()}')
