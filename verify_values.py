import sys
sys.path.insert(0, 'backend')

import pandas as pd
from services.ro_reader import load_ro
from services.disb_reader import load_disb
from services.policy_reader import load_policy
from services.payout_engine import calculate_payout

# Load the data
ro_path = "RO -Mayank.xlsx"
policy_path = "Policy - Sales RO.xlsx"
disb_path = "Disb Data - May'26 System.xlsx"

ro_df = load_ro(ro_path)
policy_df = load_policy(policy_path)
disb_df = load_disb(disb_path)
fd_df = pd.read_excel(disb_path, sheet_name="FD Data")
fd_df.columns = [str(col).strip() if isinstance(col, str) else str(col) for col in fd_df.columns]

payout_df = calculate_payout(ro_df, disb_df, policy_df, "30-Apr-2026", fd_df=fd_df)

print("="*80)
print("PAYOUT VALUES VERIFICATION")
print("="*80)

print(f"\nTotal Overall Disb: {payout_df['Overall Disb'].sum():.2f} L")
print(f"Total Payout (L): {payout_df['Payout'].sum():.2f} L")
print(f"Total FD Inc (L): {payout_df['FD Inc'].sum():.2f} L")
print(f"Total Inc (L): {payout_df['Total Inc'].sum():.2f} L")
print(f"Total Final Amount (L): {payout_df['Final Amount'].sum():.2f} L")

print(f"\nConverted to Rupees (×100000):")
print(f"Total Payout (₹): ₹{(payout_df['Payout'].sum() * 100000):,.0f}")
print(f"Total FD Inc (₹): ₹{(payout_df['FD Inc'].sum() * 100000):,.0f}")
print(f"Total Inc (₹): ₹{(payout_df['Total Inc'].sum() * 100000):,.0f}")
print(f"Total Final Amount (₹): ₹{(payout_df['Final Amount'].sum() * 100000):,.0f}")

# Check sample employee
sample = payout_df[payout_df['Overall Disb'] > 0].head(1).iloc[0]
print(f"\nSample employee:")
print(f"  Name: {sample['Employee Name']}")
print(f"  Overall Disb: {sample['Overall Disb']} L")
print(f"  Payout: {sample['Payout']} L = ₹{(sample['Payout'] * 100000):,.0f}")
print(f"  FD Inc: {sample['FD Inc']} L = ₹{(sample['FD Inc'] * 100000):,.0f}")
print(f"  Total Inc: {sample['Total Inc']} L = ₹{(sample['Total Inc'] * 100000):,.0f}")
print(f"  Final Amount: {sample['Final Amount']} L = ₹{(sample['Final Amount'] * 100000):,.0f}")
