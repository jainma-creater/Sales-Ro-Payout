import sys
sys.path.insert(0, 'backend')

import pandas as pd
from services.policy_reader import load_policy, get_policy_rate

# Load policy
policy_path = "Policy - Sales RO.xlsx"
policy_df = load_policy(policy_path)

print("="*80)
print("POLICY RATES LOADED")
print("="*80)
print(policy_df.to_string())

# Load generated report
payout_path = "backend/output/Payout_Report.xlsx"
payout_df = pd.read_excel(payout_path, sheet_name=0)

# Get a sample employee with payout
sample = payout_df[payout_df['Payout (₹)'] > 0].head(1)

print("\n\n" + "="*80)
print("SAMPLE EMPLOYEE WITH PAYOUT")
print("="*80)

if len(sample) > 0:
    row = sample.iloc[0]
    print(f"Employee Name: {row['Employee Name']}")
    print(f"Overall Disb: {row['Overall Disb']} L")
    print(f"Total HL Disb: {row['Total HL Disb']} L")
    print(f"MOB: {row['MOB']}")
    print(f"MOB Category: {row['MOB Category']}")
    print(f"Payout (₹): {row['Payout (₹)']:,.0f}")
    
    # Manual calculation
    overall_disb = row['Overall Disb']
    total_hl_disb = row['Total HL Disb']
    mob_category = row['MOB Category']
    
    policy_rate = get_policy_rate(overall_disb, mob_category, policy_df)
    expected_payout = total_hl_disb * policy_rate
    expected_payout_rupees = expected_payout * 100000
    
    print(f"\n  Policy Rate lookup: {overall_disb} L, {mob_category}")
    print(f"  Policy Rate: {policy_rate} ({policy_rate*100}%)")
    print(f"  Expected Payout (L): {total_hl_disb} × {policy_rate} = {expected_payout:.4f} L")
    print(f"  Expected Payout (₹): {expected_payout_rupees:,.0f}")
    print(f"  Actual Payout (₹): {row['Payout (₹)']:,.0f}")
    
    if abs(expected_payout_rupees - row['Payout (₹)']) > 1:
        print(f"\n  ⚠️  MISMATCH in calculation!")
    else:
        print(f"\n  ✅ Calculation verified!")

# Now check distribution across all employees
print("\n\n" + "="*80)
print("PAYOUT DISTRIBUTION BY MOB CATEGORY")
print("="*80)

mob_summary = payout_df.groupby('MOB Category').agg({
    'Overall Disb': 'sum',
    'Total HL Disb': 'sum',
    'Payout (₹)': 'sum',
    'Employee Name': 'count'
}).rename(columns={'Employee Name': 'Count'})

print(mob_summary.to_string())

# Calculate actual rate being applied
payout_df['Actual_Rate'] = payout_df['Payout (₹)'] / (payout_df['Overall Disb'] * 100000)
payout_df['Expected_Rate'] = payout_df.apply(
    lambda row: get_policy_rate(row['Overall Disb'], row['MOB Category'], policy_df),
    axis=1
)

print("\n\n" + "="*80)
print("RATE VALIDATION")
print("="*80)
print(f"Average Actual Rate: {payout_df['Actual_Rate'].mean()*100:.4f}%")
print(f"Average Expected Rate: {payout_df['Expected_Rate'].mean()*100:.4f}%")

# Compare
comparison = payout_df[['Employee Name', 'Overall Disb', 'MOB Category', 'Expected_Rate', 'Actual_Rate']].head(10)
print(f"\nSample comparison (first 10 with payout):")
print(comparison.to_string())
