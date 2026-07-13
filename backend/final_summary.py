import pandas as pd

file_path = 'output/Payout_Report.xlsx'
df = pd.read_excel(file_path)

print('FINAL PAYROLL REPORT SUMMARY')
print('='*70)
print(f'Total Employees: {len(df)}')
print(f'Employees with Payouts: {(df["Payout"] > 0).sum()}')
print(f'Total Payout Amount: {df["Payout"].sum():.2f} Lakh')
print()
print('TOP 15 PAYOUTS:')
print('-'*70)
for idx, (i, row) in enumerate(df.nlargest(15, 'Payout').iterrows(), 1):
    name = row["LO Name"][:22]
    print(f'{idx:2}. Code:{row["LO Code"]:6} | {name:22} | Disb:{row["Total HL Disb (Lakh)"]:.2f} | Payout:{row["Payout"]:.4f}')
