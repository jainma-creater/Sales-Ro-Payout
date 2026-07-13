import pandas as pd

# Read both files
ro_df = pd.read_excel('input/RO -Mayank.xlsx')
disb_df = pd.read_excel('input/Disb Data - May\'26 System.xlsx', sheet_name='Main Data')

print('CHECKING ACTUAL DATA')
print('='*70)

# Check a few LO entries to understand the format
print('\nLO FIELD SAMPLE VALUES:')
print(disb_df['LO'].unique()[:10])

# Extract codes from LO field
print('\n' + '='*70)
print('EMPLOYEES WITH DISBURSEMENT DATA:')
print('='*70)

# Get unique LO values and try to extract codes
lo_values = disb_df['LO'].dropna().unique()
print(f'Total unique LO values: {len(lo_values)}')

# Extract codes from format like "3285_arun" or "4883_sushilberwal"
codes = []
for lo in lo_values:
    parts = str(lo).split('_')
    if parts[0].isdigit():
        codes.append(int(parts[0]))

print(f'Extracted codes: {sorted(set(codes))[:20]}...')

# Check if 3285 exists
if 3285 in codes:
    print(f'\n✅ Code 3285 found in disbursement data!')
    matching_lo = [lo for lo in lo_values if str(lo).startswith('3285_')]
    print(f'LO entries: {matching_lo}')
else:
    print(f'\n❌ Code 3285 NOT in disbursement data')

# List all RO codes
print('\n' + '='*70)
print('ALL RO CODES:')
print('='*70)
print(f'Total ROs: {len(ro_df)}')
print(f'RO Codes: {sorted(ro_df["Code"].unique())[:20]}...')

# Check if 3285 is in RO master
if 3285 in ro_df['Code'].values:
    arun = ro_df[ro_df['Code'] == 3285]
    print(f'\n✅ Code 3285 found in RO Master:')
    print(arun[['Code', 'Name', 'DOJ']])
else:
    print(f'\n❌ Code 3285 NOT in RO Master')
