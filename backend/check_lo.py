import pandas as pd
from services.disb_reader import load_disb

df = load_disb('input/Disb Data - May\'26 System.xlsx')
print('Unique LO names in disbursement data:')
print(df['LO'].unique()[:20])
print(f'\nTotal unique LOs: {df["LO"].nunique()}')
print(f'Total disbursement records: {len(df)}')
