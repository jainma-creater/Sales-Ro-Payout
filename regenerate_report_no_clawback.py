import sys
sys.path.insert(0, 'backend')
from services.ro_reader import load_ro
from services.disb_reader import load_disb
from services.policy_reader import load_policy
from services.payout_engine import calculate_payout
from services.excel_export import export_payout_report
import pandas as pd

ro_df = load_ro('backend/input/RO -Mayank.xlsx')
policy_df = load_policy('backend/input/Policy - Sales RO.xlsx')
disb_df = load_disb('backend/input/Disb Data - May\'26 System.xlsx')

fd_df = pd.read_excel('backend/input/Disb Data - May\'26 System.xlsx', sheet_name='FD Data')

result_df = calculate_payout(ro_df, disb_df, policy_df, '31-MAY-2026', fd_df=fd_df)

print('Calculation complete')
print(f'Total Payout (Rupees): Rs {(result_df["Payout"].sum() * 100000):,.0f}')
print(f'Total FD Inc (Rupees): Rs {(result_df["FD Inc"].sum() * 100000):,.0f}')
print(f'Total Inc (Rupees): Rs {(result_df["Total Inc"].sum() * 100000):,.0f}')
print(f'Total Final Amount (Rupees): Rs {(result_df["Final Amount"].sum() * 100000):,.0f}')
print(f'Total Clawback (Rupees): Rs {(result_df["Clawback Amount"].sum() * 100000):,.0f}')
print(f'Employees with Claback=Yes: {(result_df["Claback"] == "Yes").sum()}')

export_payout_report(result_df, 'backend/output/Payout_Report.xlsx')
print('\nExcel exported successfully!')
