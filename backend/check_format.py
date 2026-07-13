import pandas as pd, glob, os

f = sorted(glob.glob('output/Payout_Report*.xlsx'), key=os.path.getmtime)[-1]
df = pd.read_excel(f)

print('CHECKING EXPORTED FILE FORMAT')
print('='*80)
print(f'File: {os.path.basename(f)}')
print()

# Check format
has_disb_incentive = 'Disb Incentive' in df.columns
has_payout_rupee = 'Payout' in df.columns or any('Payout' in c for c in df.columns)

if has_disb_incentive:
    print('FORMAT: Excel exported format')
    print(f'  Non-zero Disb Incentive: {(df["Disb Incentive"]>0).sum()}')
    print(f'  Total: {df["Disb Incentive"].sum():,.0f}')
    print()
    print('Sample row with payout:')
    payout_rows = df[df['Disb Incentive'] > 0].head(1)
    if len(payout_rows) > 0:
        row = payout_rows.iloc[0]
        print(f'  Code: {row["Code"]}')
        print(f'  Name: {row["Name"]}')
        print(f'  Disbursement Self: {row["Disbursement Self"]}')
        print(f'  Disb Incentive: {row["Disb Incentive"]}')
elif has_payout_rupee:
    print('FORMAT: Raw payout_engine output (NOT exported)')
    payout_col = next((c for c in df.columns if 'Payout' in c), None)
    if payout_col:
        print(f'  Non-zero payouts: {(df[payout_col]>0).sum()}')
        print(f'  Total: {df[payout_col].sum():,.0f}')
else:
    print('FORMAT: Unknown')
    print('Columns:', list(df.columns)[:10])
