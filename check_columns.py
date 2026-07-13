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

print("Loading data...")
ro_df = load_ro(ro_path)
policy_df = load_policy(policy_path)
disb_df = load_disb(disb_path)

fd_df = pd.read_excel(disb_path, sheet_name="FD Data")
fd_df.columns = [str(col).strip() if isinstance(col, str) else str(col) for col in fd_df.columns]

print("Calculating payout...")
payout_df = calculate_payout(ro_df, disb_df, policy_df, "30-Apr-2026", fd_df=fd_df)

print("\nColumns in payout_df:")
print(payout_df.columns.tolist())

print("\nFirst row:")
print(payout_df.iloc[0])

print(f"\nShape: {payout_df.shape}")
print(f"\nEmployees with Overall Disb > 0: {(payout_df['Overall Disb'] > 0).sum()}")
print(f"Total Overall Disb: {payout_df['Overall Disb'].sum():.2f} L")
print(f"Total Payout: {payout_df['Payout'].sum():.2f} L")
