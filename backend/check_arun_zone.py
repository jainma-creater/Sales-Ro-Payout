import pandas as pd

disb_df = pd.read_excel('input/Disb Data - May\'26 System.xlsx', sheet_name='Main Data')

# Find all rows for 3285_arun
arun_rows = disb_df[disb_df['LO'] == '3285_arun']

print('EMPLOYEE 3285 (ARUN) DISBURSEMENT RECORDS')
print('='*70)
print(f'Total records for 3285_arun: {len(arun_rows)}')

print('\nChecking ZONE field:')
print(f'Unique ZONE values in data: {disb_df["ZONE"].unique()[:10]}')

print('\nArun records with key fields:')
if len(arun_rows) > 0:
    print(arun_rows[['APP_NO', 'APPLICANT NAME', 'LO', 'ZONE', 'Total Disb lka']].head(20))
    
    print('\n' + '='*70)
    print('ZONE ANALYSIS:')
    print('='*70)
    zone_counts = arun_rows['ZONE'].value_counts()
    print(zone_counts)
    
    # Check for HL zones
    hl_mask = arun_rows['ZONE'].astype(str).str.contains('HL', case=False, na=False)
    print(f'\nRows with "HL" in ZONE: {hl_mask.sum()}')
    
    if hl_mask.sum() > 0:
        print('\nHL Zone records for 3285:')
        print(arun_rows[hl_mask][['APP_NO', 'ZONE', 'Total Disb lka']].head(10))
else:
    print('No records found for 3285_arun')
