import pandas as pd
import sys
sys.path.insert(0, 'backend')

from services.ro_reader import load_ro
from services.payout_engine import calculate_payout
from services.disb_reader import load_disb
from services.policy_reader import load_policy

# Load data
disb_path = r"backend\input\Disb Data - May'26 System.xlsx"
ro_path = r"backend\input\RO -Mayank.xlsx"
policy_path = r"backend\input\Policy - Sales RO.xlsx"

# Load files
ro_df = load_ro(ro_path)
disb_df = load_disb(disb_path)
policy_df = load_policy(policy_path)
fd_df = pd.read_excel(disb_path, sheet_name="FD Data")

# Run payout calculation
result_df = calculate_payout(ro_df, disb_df, policy_df, "08-JUL-2026", fd_df)

print("=" * 80)
print("🔍 CLAWBACK ANALYSIS")
print("=" * 80)

# Check clawback values
print(f"\nClaback='Yes' count: {(result_df['Claback'] == 'Yes').sum()}")
print(f"Claback='No' count: {(result_df['Claback'] == 'No').sum()}")

# Check FD values in clawback=Yes
claw_yes = result_df[result_df['Claback'] == 'Yes']
print(f"\nFD values for Claback='Yes':")
print(claw_yes['FD'].describe())

print(f"\n\nFD distribution for Claback='Yes':")
print(claw_yes['FD'].value_counts().sort_index())

# Check how many have FD between 2-4
fd_2_4 = result_df[(result_df['FD'] >= 2) & (result_df['FD'] <= 4)]
print(f"\n\nTotal employees with 2 <= FD <= 4: {len(fd_2_4)}")
print(f"  - With Claback='Yes': {(fd_2_4['Claback'] == 'Yes').sum()}")

print(f"\n\nTop 10 by FD (from Claback='Yes'):")
print(claw_yes.nlargest(10, 'FD')[['PHP Name', 'FD', 'Claback']].to_string())
