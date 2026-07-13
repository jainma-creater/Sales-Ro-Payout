import pandas as pd

# Check employee 3285 (Arun) in disbursement data
disb_df = pd.read_excel('input/Disb Data - May\'26 System.xlsx', sheet_name='Main Data')

print('CHECKING EMPLOYEE 3285 (ARUN) IN DISBURSEMENT DATA')
print('='*70)

# Look for code 3285 in LO column
print(f'\nTotal rows in disbursement: {len(disb_df)}')
print(f'LO column unique values (first 20): {disb_df["LO"].unique()[:20]}')

# Check if 3285 is in the data
if 3285 in disb_df['LO'].values:
    rows = disb_df[disb_df['LO'] == 3285]
    print(f'\n✅ Found {len(rows)} rows for LO 3285')
    print(rows[['APP_NO', 'APPLICANT NAME', 'LO', 'ZONE', 'Total Disb lka']].head(10))
elif '3285' in disb_df['LO'].astype(str).values:
    rows = disb_df[disb_df['LO'].astype(str) == '3285']
    print(f'\n✅ Found {len(rows)} rows for LO "3285" (as string)')
    print(rows[['APP_NO', 'APPLICANT NAME', 'LO', 'ZONE', 'Total Disb lka']].head(10))
else:
    print('\n❌ Employee 3285 NOT found in disbursement data')
    print(f'\nLO values containing "3285": {disb_df[disb_df["LO"].astype(str).str.contains("3285", na=False)]}')

# Check policy rates for 20 Lakh
print('\n' + '='*70)
print('POLICY RATES FOR 20 LAKH:')
print('='*70)
policy_df = pd.read_excel('input/Policy - Sales RO.xlsx')
print(policy_df.iloc[12:, :].head(10))

print('\nFor 20 Lakh in >3 MOB category:')
print('Should be in slab: 20-24.99')
print('Expected rate: 0.003')
print('Expected payout: 20.00 * 0.003 = 0.06 Lakh = ₹6,000')
