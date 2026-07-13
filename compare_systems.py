import pandas as pd
import sys
sys.path.insert(0, 'backend')

from services.ro_reader import load_ro
from services.payout_engine import calculate_payout
from services.disb_reader import load_disb
from services.policy_reader import load_policy

# Load my data
disb_path = r"backend\input\Disb Data - May'26 System.xlsx"
ro_path = r"backend\input\RO -Mayank.xlsx"
policy_path = r"backend\input\Policy - Sales RO.xlsx"

ro_df = load_ro(ro_path)
disb_df = load_disb(disb_path)
policy_df = load_policy(policy_path)
fd_df = pd.read_excel(disb_path, sheet_name="FD Data")

# Calculate payout
my_df = calculate_payout(ro_df, disb_df, policy_df, "08-JUL-2026", fd_df)

# Load reference
ref_file = r"c:\Users\Mayank Jain\Downloads\RO Inct - May'26.xlsx"
ref_df = pd.read_excel(ref_file)

print("=" * 80)
print("🔍 COMPARING MY SYSTEM VS REFERENCE")
print("=" * 80)

# Merge on Code
comparison = pd.merge(
    my_df[['Employee Code', 'Employee Name', 'Payout', 'FD Inc', 'Total Inc', 'Clawback Amount', 'Final Amount', 'Claback']],
    ref_df[['Code', 'Name', 'Incentive Disbursement', 'FD Incentive', 'Total Incentive', 'Clawback 20%', 'Grand Incentive Total -Capped Rs-80000/-']],
    left_on='Employee Code',
    right_on='Code',
    how='left'
)

print(f"\nSample comparison (first 10 rows):")
print(comparison[['Employee Name', 'Payout', 'FD Inc', 'Total Inc', 'Clawback Amount', 'Final Amount', 
                 'Total Incentive', 'Clawback 20%', 'Grand Incentive Total -Capped Rs-80000/-']].head(10).to_string())

# Check specific employee
print(f"\n" + "=" * 80)
print("🔍 SPECIFIC EMPLOYEE: Sakthivelavan (Code 1741)")
print("=" * 80)

my_emp = my_df[my_df['Employee Code'] == 1741]
ref_emp = ref_df[ref_df['Code'] == 1741]

if len(my_emp) > 0:
    print(f"\nMy System:")
    print(f"  Payout: ₹{my_emp['Payout'].values[0]:,.0f}")
    print(f"  FD Inc: ₹{my_emp['FD Inc'].values[0]:,.0f}")
    print(f"  Total Inc: ₹{my_emp['Total Inc'].values[0]:,.0f}")
    print(f"  Clawback Amount: ₹{my_emp['Clawback Amount'].values[0]:,.0f}")
    print(f"  Final Amount: ₹{my_emp['Final Amount'].values[0]:,.0f}")
    print(f"  Claback: {my_emp['Claback'].values[0]}")

if len(ref_emp) > 0:
    print(f"\nReference:")
    print(f"  Incentive Disbursement: ₹{ref_emp['Incentive Disbursement'].values[0]:,.0f}")
    print(f"  FD Incentive: ₹{ref_emp['FD Incentive'].values[0]:,.0f}")
    print(f"  Total Incentive: ₹{ref_emp['Total Incentive'].values[0]:,.0f}")
    print(f"  Clawback 20%: ₹{ref_emp['Clawback 20%'].values[0]:,.0f}")
    print(f"  Grand Incentive Total: ₹{ref_emp['Grand Incentive Total -Capped Rs-80000/-'].values[0]:,.0f}")

# Check totals
print(f"\n" + "=" * 80)
print("📊 TOTAL COMPARISON")
print("=" * 80)

my_totals = my_df.sum(numeric_only=True)
ref_totals = ref_df.sum(numeric_only=True)

print(f"\nMy System Totals:")
print(f"  Total Payout: ₹{my_totals['Payout']:,.0f}")
print(f"  Total FD Inc: ₹{my_totals['FD Inc']:,.0f}")
print(f"  Total Inc: ₹{my_totals['Total Inc']:,.0f}")
print(f"  Total Clawback: ₹{my_totals['Clawback Amount']:,.0f}")
print(f"  Total Final Amount: ₹{my_totals['Final Amount']:,.0f}")

print(f"\nReference Totals:")
print(f"  Total Incentive Disbursement: ₹{ref_totals['Incentive Disbursement']:,.0f}")
print(f"  Total FD Incentive: ₹{ref_totals['FD Incentive']:,.0f}")
print(f"  Total Incentive: ₹{ref_totals['Total Incentive']:,.0f}")
print(f"  Total Clawback: ₹{ref_totals['Clawback 20%']:,.0f}")
print(f"  Total Grand Incentive: ₹{ref_totals['Grand Incentive Total -Capped Rs-80000/-']:,.0f}")
