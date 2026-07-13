import pandas as pd
import sys
sys.path.insert(0, '.')

from services.ro_reader import load_ro
from services.payout_engine import calculate_payout
from services.disb_reader import load_disb
from services.policy_reader import load_policy

# Load data
disb_path = r"input\Disb Data - May'26 System.xlsx"
ro_path = r"input\RO -Mayank.xlsx"
policy_path = r"input\Policy - Sales RO.xlsx"

# Load files
ro_df = load_ro(ro_path)
disb_df = load_disb(disb_path)
policy_df = load_policy(policy_path)
fd_df = pd.read_excel(disb_path, sheet_name="FD Data")

# Run payout calculation
result_df = calculate_payout(ro_df, disb_df, policy_df, "08-JUL-2026", fd_df)

print("\n=== COLUMNS IN RESULT ===")
print(result_df.columns.tolist())

# Find arunsahu - check for both 'Name' and other possible name columns
name_col = None
for col in result_df.columns:
    if 'name' in col.lower():
        name_col = col
        break

if name_col:
    arun = result_df[result_df[name_col].astype(str).str.lower().str.contains('arun', case=False, na=False)]
    print(f"\n=== ARUNSAHU IN FINAL REPORT (using column: {name_col}) ===")
    if len(arun) > 0:
        cols = [c for c in ['Code', name_col, 'PHP Name', 'FD', 'Claback'] if c in result_df.columns]
        print(arun[cols].to_string())
    else:
        print("Not found")
else:
    print("Name column not found")

# Check all with FD > 0
with_fd = result_df[result_df['FD'] > 0]
print(f"\n=== FD SUMMARY ===")
print(f"Employees with FD: {len(with_fd)}")
print(f"Total FD records: {result_df['FD'].sum():.0f}")
print(f"Employees with FD > 3: {(result_df['FD'] > 3).sum()}")

if len(with_fd) > 0 and name_col:
    print(f"\nTop 10 by FD:")
    cols = [c for c in ['Code', name_col, 'FD'] if c in with_fd.columns]
    print(with_fd.nlargest(10, 'FD')[cols].to_string())
