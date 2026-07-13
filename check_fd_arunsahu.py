import pandas as pd
from backend.services.ro_reader import load_ro
from backend.services.payout_engine import calculate_payout
from backend.services.disb_reader import load_disb
from backend.services.policy_reader import load_policy

# Load data
disb_path = r"c:\Users\Mayank Jain\Desktop\sales-ro-payout\backend\input\Disb Data - May'26 System.xlsx"
ro_path = r"c:\Users\Mayank Jain\Desktop\sales-ro-payout\backend\input\RO -Mayank.xlsx"
policy_path = r"c:\Users\Mayank Jain\Desktop\sales-ro-payout\backend\input\Policy - Sales RO.xlsx"

# Load files
ro_df = load_ro(ro_path)
disb_df = load_disb(disb_path)
policy_df = load_policy(policy_path)
fd_df = pd.read_excel(disb_path, sheet_name="FD Data")

# Run payout calculation
result_df = calculate_payout(ro_df, disb_df, policy_df, "08-JUL-2026", fd_df)

# Find arunsahu
arun = result_df[result_df['Name'].astype(str).str.lower().str.contains('arun', case=False, na=False)]
print("=" * 80)
print("🔍 ARUNSAHU IN FINAL REPORT")
print("=" * 80)
print(arun[['Code', 'Name', 'PHP Name', 'FD', 'Claback', 'Payout', 'FD Inc']].to_string())

# Check all with FD > 0
print("\n" + "=" * 80)
print("📊 ALL EMPLOYEES WITH FD > 0")
print("=" * 80)

with_fd = result_df[result_df['FD'] > 0].sort_values('FD', ascending=False)
print(f"\nTotal employees with FD: {len(with_fd)}")
print(f"\nTop 20:")
print(with_fd[['Code', 'Name', 'FD', 'Claback', 'FD Inc']].head(20).to_string())

# Check employees with FD > 3
with_fd_3 = result_df[result_df['FD'] > 3]
print(f"\n✅ Employees with FD > 3: {len(with_fd_3)}")
if len(with_fd_3) > 0:
    print(with_fd_3[['Code', 'Name', 'FD', 'FD Inc']].to_string())

# Summary
print(f"\n" + "=" * 80)
print("📊 FD SUMMARY")
print("=" * 80)
print(f"Total Employees with FD > 0: {(result_df['FD'] > 0).sum()}")
print(f"Total Employees with FD > 3: {(result_df['FD'] > 3).sum()}")
print(f"Total FD Records Matched: {result_df['FD'].sum()}")
print(f"Total FD Inc: ₹{(result_df['FD Inc'] * 100000).sum():,.0f}")
