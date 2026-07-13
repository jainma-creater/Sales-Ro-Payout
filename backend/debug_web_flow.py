import pandas as pd
import os
from datetime import datetime
from services.ro_reader import load_ro
from services.disb_reader import load_disb
from services.policy_reader import load_policy
from services.payout_engine import calculate_payout
from services.excel_export import export_payout_report

# Simulate the web upload process
reference_date = "2026-07-30"  # Web form sends as YYYY-MM-DD
print(f"Reference date from form: {reference_date}")

# Convert format
ref_date_obj = datetime.strptime(reference_date, "%Y-%m-%d")
ref_date_str = ref_date_obj.strftime("%d-%b-%Y")
print(f"Converted to: {ref_date_str}")

# Load the files
ro_path = "input/RO -Mayank.xlsx"
policy_path = "input/Policy - Sales RO.xlsx"
disb_path = "input/Disb Data - May'26 System.xlsx"

print("\n[STEP 1] Loading RO data...")
ro_df = load_ro(ro_path)
print(f"Loaded {len(ro_df)} RO records")
print(ro_df[['Code', 'Name']].head())

print("\n[STEP 2] Loading Policy data...")
policy_df = load_policy(policy_path)
print(f"Policy slabs:\n{policy_df}")

print("\n[STEP 3] Loading Disbursement data...")
disb_df = load_disb(disb_path)
print(f"Loaded {len(disb_df)} disbursement records")
print(disb_df[['LO', 'Total HL Disbursement']].head())

print("\n[STEP 4] Calculating payout...")
payout_df = calculate_payout(ro_df, disb_df, policy_df, ref_date_str)
print(f"Calculated for {len(payout_df)} employees")
print(f"Non-zero payouts: {(payout_df['Payout'] > 0).sum()}")
print(f"Total payout: {payout_df['Payout'].sum():.2f} Lakh")
print()
print("Sample with payouts:")
print(payout_df[payout_df['Payout'] > 0][['Employee Code', 'Employee Name', 'Total HL Disbursement', 'Payout']].head(10))
