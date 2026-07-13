import pandas as pd, sys, glob, os
sys.path.insert(0,'.')

from services.ro_reader import load_ro
from services.disb_reader import load_disb
from services.policy_reader import load_policy
from services.payout_engine import calculate_payout
from services.excel_export import export_payout_report

ro_f   = sorted(glob.glob('input/ro_*.xlsx'),   key=os.path.getmtime)[-1]
disb_f = sorted(glob.glob('input/disb_*.xlsx'), key=os.path.getmtime)[-1]
pol_f  = sorted(glob.glob('input/Policy*.xlsx'), key=os.path.getmtime)[-1]

print('='*80)
print('FULL PIPELINE DEBUG')
print('='*80)
print()

# Step 1: Load files
print('STEP 1: Load Input Files')
print('-'*80)
ro_df   = load_ro(ro_f)
disb_df = load_disb(disb_f)
pol_df  = load_policy(pol_f)

print(f'RO loaded: {len(ro_df)} rows')
print(f'Disb loaded: {len(disb_df)} rows')
print(f'Policy loaded: {len(pol_df)} rows')
print()

# Step 2: Calculate payouts
print('STEP 2: Calculate Payouts')
print('-'*80)
result = calculate_payout(ro_df, disb_df, pol_df, '31-May-2026')
print(f'Result: {len(result)} rows')
print()

# Check payout values BEFORE export
payout_col = 'Payout (₹)'
print('BEFORE EXPORT - Payout column values:')
print(f'  Column name: {payout_col}')
print(f'  Data type: {result[payout_col].dtype}')
print(f'  Non-zero count: {(result[payout_col]>0).sum()}')
print(f'  Min: {result[payout_col].min()}')
print(f'  Max: {result[payout_col].max()}')
print(f'  Mean: {result[payout_col].mean():.2f}')
print()

print('Sample Code 48 from calculation result:')
code48 = result[result['Code_internal']==48].head(1)
if len(code48) > 0:
    print(f'  Code: {code48["Code"].values[0]}')
    print(f'  Name: {code48["Employee_Name"].values[0]}')
    print(f'  Payout (₹): {code48[payout_col].values[0]}')
    print(f'  FD: {code48["FD"].values[0]}')
    print(f'  Total Inc (₹): {code48["Total Inc (₹)"].values[0]}')
print()

# Step 3: Export to Excel
print('STEP 3: Export to Excel')
print('-'*80)
out = export_payout_report(result)
print(f'Output file: {out}')
print()

# Step 4: Read exported file
print('STEP 4: Read Exported Excel')
print('-'*80)
df_out = pd.read_excel(out)
print(f'Exported rows: {len(df_out)}')
print(f'Exported columns: {len(df_out.columns)}')
print()

print('EXPORTED COLUMN NAMES:')
for i, col in enumerate(df_out.columns, 1):
    print(f'  {i}. {col}')
print()

print('Sample exported row (Code 48):')
code48_exported = df_out[df_out['Code']==48].head(1)
if len(code48_exported) > 0:
    print(f'  Code: {code48_exported["Code"].values[0]}')
    print(f'  Name: {code48_exported["Name"].values[0]}')
    print(f'  Disb Incentive: {code48_exported["Disb Incentive"].values[0]}')
    print(f'  Total FD: {code48_exported["Total FD"].values[0]}')
    print(f'  Total Incentive: {code48_exported["Total Incentive"].values[0]}')
print()

print('First 5 rows of exported file:')
print(df_out[['Code', 'Name', 'Disb Incentive', 'Total FD', 'Total Incentive']].head(5).to_string())
print()

print('Statistics:')
print(f'  Non-zero Disb Incentive: {(df_out["Disb Incentive"]>0).sum()}')
print(f'  Non-zero Total FD: {(df_out["Total FD"]>0).sum()}')
print(f'  Non-zero Total Incentive: {(df_out["Total Incentive"]>0).sum()}')
