import pandas as pd
import sys, glob, os
sys.path.insert(0,'.')

from services.disb_reader import load_disb

# Get latest disb file
disb_f = sorted(glob.glob('input/disb_*.xlsx'), key=os.path.getmtime)[-1] if glob.glob('input/disb_*.xlsx') else None

if not disb_f:
    print("No disb file found in input/")
    # Check backend/input
    disb_f = sorted(glob.glob('backend/input/disb_*.xlsx'), key=os.path.getmtime)[-1] if glob.glob('backend/input/disb_*.xlsx') else None
    if not disb_f:
        print("No disb file found in backend/input either")
        exit(1)

print(f"Testing disb_reader with: {os.path.basename(disb_f)}")
print()

# Load with disb_reader
disb_df = load_disb(disb_f)

print('DISB_DF COLUMNS:', list(disb_df.columns))
print('DISB_DF SHAPE:', disb_df.shape)
print()

print('First 3 rows:')
print(disb_df.head(3))
print()

print('Data types:')
print(disb_df.dtypes)
print()

print('Sample values:')
print('Self_Sourced_Total sample:', disb_df['Self_Sourced_Total'].head(5).values)
print('Key_Partner_Total sample:', disb_df['Key_Partner_Total'].head(5).values)
print('Total HL Disbursement sample:', disb_df['Total HL Disbursement'].head(5).values)
print()

print('Statistics:')
print(disb_df[['Self_Sourced_Total', 'Key_Partner_Total', 'Total HL Disbursement']].describe())
