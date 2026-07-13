import pandas as pd
from services.disb_reader import load_disb
from services.ro_reader import load_ro

# Load processed data
disb_df = load_disb('input/Disb Data - May\'26 System.xlsx')

print('DISBURSEMENT DATA AFTER PROCESSING')
print('='*70)
print(f'Shape: {disb_df.shape}')
print(f'Columns: {list(disb_df.columns)}')
print()

# Check for 3285_arun
if '3285_arun' in disb_df['LO'].values:
    arun_disb = disb_df[disb_df['LO'] == '3285_arun']
    print(f'✅ Found 3285_arun:')
    print(arun_disb)
else:
    print(f'❌ 3285_arun not found in grouped data')
    print(f'LO values starting with 3285: {disb_df[disb_df["LO"].astype(str).str.startswith("3285")]}')

print('\n' + '='*70)
print('CHECKING RO MASTER DATA')
print('='*70)
ro_df = load_ro('input/RO -Mayank.xlsx')
print(f'Shape: {ro_df.shape}')
print(f'Columns: {list(ro_df.columns)}')

if 3285 in ro_df['Code'].values:
    arun_ro = ro_df[ro_df['Code'] == 3285]
    print(f'\n✅ Found code 3285:')
    print(arun_ro)
