import pandas as pd
import glob, os

# Read the latest output file
f = sorted(glob.glob('output/Payout_Report*.xlsx'), key=os.path.getmtime)[-1]
df = pd.read_excel(f)

print('='*80)
print('ANALYZING LATEST OUTPUT FILE')
print('='*80)
print(f'File: {os.path.basename(f)}')
print()

# Check the calculated values BEFORE export conversion
print('Raw column values (before format conversion):')
print()

# Sample row with Code 48
code48 = df[df['Code']==48].iloc[0] if (df['Code']==48).any() else None

if code48 is not None:
    print('Code 48 row:')
    print(f'  Code: {code48["Code"]}')
    print(f'  Name: {code48["Name"]}')
    print(f'  Disbursement Self: {code48["Disbursement Self"]}')
    print(f'  Disbursement amount (Connector ): {code48["Disbursement amount (Connector )"]}')
    print(f'  Total Disb: {code48["Total Disb"]}')
    print(f'  Disb Incentive: {code48["Disb Incentive"]}')
    print(f'  Total FD: {code48["Total FD"]}')
    print(f'  Total Incentive: {code48["Total Incentive"]}')
print()

# Check if Disb Incentive has ANY non-zero values
non_zero_disb = (df['Disb Incentive'] > 0).sum()
print(f'Non-zero Disb Incentive: {non_zero_disb}')
print()

# Show all rows with non-zero Disb Incentive
if non_zero_disb > 0:
    print('Rows with non-zero Disb Incentive (first 10):')
    nz = df[df['Disb Incentive'] > 0][['Code', 'Name', 'Disbursement Self', 'Disb Incentive']].head(10)
    print(nz.to_string())
else:
    print('ERROR: NO ROWS WITH NON-ZERO DISB INCENTIVE!')
    print()
    print('First 5 rows for debugging:')
    print(df[['Code', 'Name', 'Disbursement Self', 'Disb Incentive']].head(5).to_string())
