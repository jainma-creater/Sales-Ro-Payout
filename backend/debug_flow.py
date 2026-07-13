import pandas as pd
import glob, os
from utils.validator import validate_disbursement_file

# Find the latest output to trace back which input files were used
output_f = sorted(glob.glob('output/Payout_Report*.xlsx'), key=os.path.getmtime)[-1]
output_time = os.path.getmtime(output_f)

print(f'Latest output file: {os.path.basename(output_f)}')
print(f'Modified time: {pd.Timestamp(output_time)}')
print()

# List all files with timestamps to find matching input files
print('Looking for input files around that time...')
print('backend/input:', glob.glob('backend/input/*'))
print('input:', glob.glob('input/*'))
print()

# Check what test files are available
test_files_disb = glob.glob('*.xlsx') + glob.glob('*disb*')
test_files_ro = glob.glob('RO*.xlsx') + glob.glob('ro*.xlsx')
test_files_policy = glob.glob('Policy*.xlsx') + glob.glob('policy*.xlsx')

print('XLSX files in root:')
for f in glob.glob('*.xlsx')[:20]:
    print(f'  {f}')
print()

# Check if we can infer from the calculation output
df_out = pd.read_excel(output_f)
print('Output file analysis:')
print(f'  Total rows: {len(df_out)}')
print(f'  Columns: {len(df_out.columns)}')
print()

# Sample some values
print('Sample values to understand scale:')
print(df_out[['Code', 'Disbursement Self', 'Total Disb', 'Disb Incentive']].head(10))
