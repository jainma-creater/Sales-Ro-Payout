import pandas as pd, sys, glob, os
sys.path.insert(0,'.')

from services.ro_reader import load_ro
from services.disb_reader import load_disb
from services.policy_reader import load_policy
from services.payout_engine import calculate_payout
from services.excel_export import export_payout_report

ro_f = 'input/ro_test.xlsx'
disb_f = 'input/disb_test.xlsx'
pol_f = 'input/Policy_test.xlsx'

print('='*80)
print('TESTING PIPELINE WITH FIXES')
print('='*80)
print()

try:
    print('STEP 1: Load files')
    print('-'*80)
    ro_df = load_ro(ro_f)
    disb_df = load_disb(disb_f)
    pol_df = load_policy(pol_f)
    print(f'✓ RO: {len(ro_df)} rows')
    print(f'✓ Disb: {len(disb_df)} rows')
    print(f'✓ Policy: {len(pol_df)} rows')
    print()
    
    print('STEP 2: Disb reader output')
    print('-'*80)
    print('Disb columns:', list(disb_df.columns))
    print('Sample disb values:')
    print(disb_df[['LO_Normalized', 'Total HL Disbursement', 'Self_Sourced_Total']].head(3))
    print()
    
    print('STEP 3: Calculate payout')
    print('-'*80)
    result = calculate_payout(ro_df, disb_df, pol_df, '31-May-2026')
    print(f'✓ Result: {len(result)} rows')
    print()
    
    print('STEP 4: Check payout values')
    print('-'*80)
    payout_col = 'Payout (₹)'
    print(f'Non-zero payouts: {(result[payout_col]>0).sum()}')
    print(f'Total payout: {result[payout_col].sum():,.0f}')
    print()
    
    print('Sample data (Code 48):')
    employee_code_col = 'Employee Code'
    code48 = result[result[employee_code_col]==48].iloc[0] if (result[employee_code_col]==48).any() else None
    if code48 is not None:
        print(f'  Employee Code: {code48[employee_code_col]}')
        print(f'  Self (rupees): {code48["Self"]:,.0f}')
        print(f'  Overall Disb (rupees): {code48["Overall Disb"]:,.0f}')
        print(f'  Payout (₹): {code48[payout_col]:,.0f}')
        print(f'  FD: {code48["FD"]}')
        print(f'  Total Inc (₹): {code48["Total Inc (₹)"]:,.0f}')
    else:
        print('  Employee Code 48 not found in results')
    print()
    
    print('STEP 5: Export to Excel')
    print('-'*80)
    out = export_payout_report(result)
    print(f'✓ Output: {os.path.basename(out)}')
    print()
    
    print('STEP 6: Verify export format')
    print('-'*80)
    df_out = pd.read_excel(out)
    print(f'Exported columns: {len(df_out.columns)}')
    print()
    
    # Check if exported format (with 'Code' and 'Disb Incentive') or raw format
    if 'Code' in df_out.columns:
        print('✅ Export successful - using exported format')
        code48_exp = df_out[df_out['Code']==48].iloc[0] if (df_out['Code']==48).any() else None
        if code48_exp is not None:
            print('Code 48 in export:')
            print(f'  Disbursement Self (Lakhs): {code48_exp["Disbursement Self"]}')
            if 'Disb Incentive' in df_out.columns:
                print(f'  Disb Incentive: {code48_exp["Disb Incentive"]}')
        else:
            print('Code 48 not in export')
    elif 'Employee Code' in df_out.columns:
        print('⚠ Export not applied - using raw format')
    else:
        print('❓ Unknown format')
    print()
    
    if code48_exp["Disb Incentive"] > 0:
        print('✅ SUCCESS! Payout is now calculated correctly!')
    else:
        print('⚠ Disb Incentive is still 0 - need to debug further')
        
except Exception as e:
    print(f'ERROR: {e}')
    import traceback
    traceback.print_exc()
