import pandas as pd

# Read the raw policy file to see the complete policy
policy_raw = pd.read_excel('input/Policy - Sales RO.xlsx')

print('COMPLETE POLICY FILE CONTENT')
print('='*80)
print(policy_raw.to_string())

print('\n' + '='*80)
print('LOOKING FOR <10 LAKH SLAB:')
print('='*80)

# Check rows 12 onwards for any slab data
for idx in range(12, len(policy_raw)):
    row = policy_raw.iloc[idx]
    print(f'Row {idx}: {row.values}')
