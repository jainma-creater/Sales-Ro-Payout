import sys, glob, os, pandas as pd
sys.path.insert(0,'.')

from services.payout_engine import calculate_payout
from services.ro_reader import load_ro
from services.disb_reader import load_disb  
from services.policy_reader import load_policy
from services.excel_export import export_payout_report
from openpyxl import load_workbook

ro_f = sorted(glob.glob('input/ro_*.xlsx'), key=os.path.getmtime)[-1]
disb_f = sorted(glob.glob('input/disb_*.xlsx'), key=os.path.getmtime)[-1]
pol_f = sorted(glob.glob('input/Policy*.xlsx'), key=os.path.getmtime)[-1]

ro_df = load_ro(ro_f)
disb_df = load_disb(disb_f)
pol_df = load_policy(pol_f)

result = calculate_payout(ro_df, disb_df, pol_df, '31-May-2026')
out = export_payout_report(result)

# Read the actual Excel file with openpyxl to see formatting
wb = load_workbook(out)
ws = wb.active

print('EXCEL FORMAT TEST')
print('='*60)
print()
print('All columns with their formats and values:')
print()

# Check row 2 (first data row) - all columns
for col_num in range(1, 23):
    cell = ws.cell(2, col_num)
    header = ws.cell(1, col_num).value
    print(f'{header:40s} Value={str(cell.value):12s} Format={cell.number_format}')
