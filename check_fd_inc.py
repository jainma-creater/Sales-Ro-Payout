import sys
sys.path.insert(0, 'backend')

import pandas as pd
from services.ro_reader import load_ro
from services.disb_reader import load_disb
from services.policy_reader import load_policy
from services.payout_engine import calculate_payout

# Load and calculate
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
print("FD INC ANALYSIS")
print("="*80)

# Check raw values
print(f"\nRaw payout_df values (in Lakhs):")
print(f"Total Payout: {payout_df['Payout'].sum():.4f} L")
print(f"Total FD Inc: {payout_df['FD Inc'].sum():.4f} L")
print(f"Total Total Inc: {payout_df['Total Inc'].sum():.4f} L")

# Employees with FD bonus
fd_bonus_employees = payout_df[payout_df['FD Inc'] > 0]
print(f"\nEmployees with FD Inc > 0: {len(fd_bonus_employees)}")
if len(fd_bonus_employees) > 0:
    print(f"First 5 employees with FD bonus:")
    sample = fd_bonus_employees[['Employee Name', 'FD', 'FD Inc', 'Payout', 'Total Inc']].head(5)
    print(sample.to_string())

# Check FD distribution
fd_dist = payout_df[payout_df['FD'] > 0].groupby('FD').size()
print(f"\n\nFD Count Distribution:")
print(fd_dist.to_string())

fd_with_bonus = payout_df[payout_df['FD'] > 3]
print(f"\nEmployees with FD > 3: {len(fd_with_bonus)}")
print(f"Sample:")
if len(fd_with_bonus) > 0:
    print(fd_with_bonus[['Employee Name', 'FD', 'FD Inc']].head(5).to_string())

# Verify FD Inc calculation
print(f"\n\nFD Inc Calculation Verification:")
print(f"FD Inc value for FD > 3: {payout_df[payout_df['FD'] > 3]['FD Inc'].iloc[0] if len(payout_df[payout_df['FD'] > 3]) > 0 else 'N/A'}")
print(f"Expected: 0.015 L (1500 Rupees)")
print(f"Number of employees with FD > 3: {(payout_df['FD'] > 3).sum()}")
print(f"Total FD Inc expected: {(payout_df['FD'] > 3).sum() * 0.015:.4f} L")
print(f"Total FD Inc actual: {payout_df[payout_df['FD Inc'] > 0]['FD Inc'].sum():.4f} L")
