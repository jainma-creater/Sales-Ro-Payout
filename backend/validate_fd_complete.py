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

print("=" * 80)
print("✅ COMPREHENSIVE FD VALIDATION REPORT")
print("=" * 80)

# Load files
ro_df = load_ro(ro_path)
disb_df = load_disb(disb_path)
policy_df = load_policy(policy_path)
fd_df = pd.read_excel(disb_path, sheet_name="FD Data")

# Run payout calculation
result_df = calculate_payout(ro_df, disb_df, policy_df, "08-JUL-2026", fd_df)

print(f"\n📊 TOTAL STATISTICS")
print(f"   Employees in Report: {len(result_df)}")
print(f"   Employees with FD > 0: {(result_df['FD'] > 0).sum()}")
print(f"   Employees with FD > 3: {(result_df['FD'] > 3).sum()}")
print(f"   Total FD Records: {result_df['FD'].sum():.0f}")

print(f"\n💰 FINANCIAL BREAKDOWN")
print(f"   Total FD Inc (₹): ₹{(result_df['FD Inc'] * 100000).sum():,.0f}")
print(f"   Total Payout (₹): ₹{(result_df['Payout'] * 100000).sum():,.0f}")
print(f"   Total Inc (₹): ₹{(result_df['Total Inc'] * 100000).sum():,.0f}")
print(f"   Total Final Amount (₹): ₹{(result_df['Final Amount'] * 100000).sum():,.0f}")

print(f"\n🎯 TOP 10 EMPLOYEES BY FD COUNT")
col_code = 'Employee Code' if 'Employee Code' in result_df.columns else 'Code'
top_fd = result_df.nlargest(10, 'FD')[[col_code, 'PHP Name', 'FD', 'Claback', 'FD Inc']]
for idx, row in top_fd.iterrows():
    print(f"   {row['PHP Name']:30s} | FD: {row['FD']:2.0f} | Claback: {row['Claback']:3s} | FD Inc: ₹{row['FD Inc']*100000:7,.0f}")

print(f"\n✅ SPECIFIC EMPLOYEE CHECKS")

# Check specific employees mentioned
check_names = ['arunsahu', 'sagar pal', 'adarsh', 'pratik']
for check in check_names:
    emp = result_df[result_df['PHP Name'].astype(str).str.lower().str.contains(check, case=False, na=False)]
    if len(emp) > 0:
        for idx, row in emp.iterrows():
            status = "✅" if row['FD'] > 0 else "❌"
            print(f"   {status} {row['PHP Name']:30s} | FD: {row['FD']:2.0f} | Claback: {row['Claback']:3s}")

print(f"\n📋 CLABACK & DISCOUNT SUMMARY")
print(f"   Employees with Claback='Yes': {(result_df['Claback'] == 'Yes').sum()}")
print(f"   Employees with Claback='No': {(result_df['Claback'] == 'No').sum()}")

print(f"\n" + "=" * 80)
print("✅ FD VALIDATION COMPLETE")
print("=" * 80)
