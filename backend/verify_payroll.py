import pandas as pd
import os

file_path = 'output/Payout_Report.xlsx'
if os.path.exists(file_path):
    df = pd.read_excel(file_path)
    print('Excel Report Summary:')
    print(f'Total Rows: {len(df)}')
    print(f'Total Payout: {df["Payout"].sum():.2f} Lakh')
    print(f'Non-zero payouts: {(df["Payout"] > 0).sum()}')
    print()
    print('Top 10 Payouts:')
    top = df[df['Payout'] > 0].nlargest(10, 'Payout')
    for idx, row in top.iterrows():
        print(f'{row["LO Code"]:6} | {row["LO Name"]:20} | Disb: {row["Total HL Disb (Lakh)"]:.2f} | Payout: {row["Payout"]:.4f}')
else:
    print('File not found')
