import pandas as pd, sys, glob, os
sys.path.insert(0,'.')

print('='*70)
print('CHECKING CURRENT INPUT FILES IN SYSTEM')
print('='*70)

ro_f   = sorted(glob.glob('input/ro_*.xlsx'),   key=os.path.getmtime)[-1]
disb_f = sorted(glob.glob('input/disb_*.xlsx'), key=os.path.getmtime)[-1]
pol_f  = sorted(glob.glob('input/Policy*.xlsx'), key=os.path.getmtime)[-1]

print('Files Currently in Use:')
print(f'  RO  : {os.path.basename(ro_f)}')
print(f'  Disb: {os.path.basename(disb_f)}')
print(f'  Pol : {os.path.basename(pol_f)}')
print()

# Check file structure
for fname, fpath in [('RO', ro_f), ('Disb', disb_f), ('Policy', pol_f)]:
    try:
        xls = pd.ExcelFile(fpath)
        print(f'{fname} file:')
        print(f'  Sheets: {xls.sheet_names}')
        df = pd.read_excel(fpath, sheet_name=0, nrows=1)
        df.columns = [str(c).strip() for c in df.columns]
        print(f'  Columns: {list(df.columns)[:8]}...')
    except Exception as e:
        print(f'  ERROR: {e}')
print()

# Run full pipeline
from services.ro_reader import load_ro
from services.disb_reader import load_disb
from services.policy_reader import load_policy
from services.payout_engine import calculate_payout
from services.excel_export import export_payout_report

try:
    ro_df   = load_ro(ro_f)
    disb_df = load_disb(disb_f)
    pol_df  = load_policy(pol_f)
    result  = calculate_payout(ro_df, disb_df, pol_df, '31-May-2026')
    out     = export_payout_report(result)
    df_out  = pd.read_excel(out)
    
    payout_col = 'Payout (₹)'
    print('PIPELINE RESULTS:')
    print(f'  Total Employees: {len(result)}')
    print(f'  With Payout: {(result[payout_col]>0).sum()}')
    print(f'  Total Payout: {result[payout_col].sum():,.0f}')
    print()
    print('Output file saved to:', out)
    print()
    print('First 3 rows:')
    print(df_out[['Code', 'Name', 'Disb Incentive', 'Total FD', 'Total Incentive']].head(3).to_string())
    
except Exception as e:
    print(f'ERROR in pipeline: {e}')
    import traceback
    traceback.print_exc()
