import pandas as pd

ref_file = r"c:\Users\Mayank Jain\Downloads\RO Inct - May'26.xlsx"
ref_df = pd.read_excel(ref_file)

print("=" * 80)
print("🔍 CHECKING 80,000 CAP")
print("=" * 80)

# Check if Grand Incentive Total is capped at 80000
exceeds_cap = ref_df[ref_df['Grand Incentive Total -Capped Rs-80000/-'] == 80000]
print(f"\nEmployees capped AT ₹80,000: {len(exceeds_cap)}")

if len(exceeds_cap) > 0:
    print("Sample:")
    print(exceeds_cap[['Code', 'Name', 'Total Incentive', 'Clawback 20%', 'Grand Incentive Total -Capped Rs-80000/-']].head())

# Check if values approach 80000
near_cap = ref_df[ref_df['Grand Incentive Total -Capped Rs-80000/-'] > 50000]
print(f"\nEmployees with Final Amount > ₹50,000: {len(near_cap)}")
if len(near_cap) > 0:
    print("Sample:")
    print(near_cap[['Code', 'Name', 'Total Incentive', 'Grand Incentive Total -Capped Rs-80000/-']].head())

# Check the actual max
max_val = ref_df['Grand Incentive Total -Capped Rs-80000/-'].max()
print(f"\nMax Grand Incentive Total: ₹{max_val:,.0f}")

# Find the employee with max
max_emp = ref_df[ref_df['Grand Incentive Total -Capped Rs-80000/-'] == max_val]
print(f"\nEmployee with max:")
print(max_emp[['Code', 'Name', 'Total Incentive', 'Grand Incentive Total -Capped Rs-80000/-']].to_string())

# So the cap doesn't seem to apply - it's just a column name
# Let me verify the clawback logic one more time

print(f"\n" + "=" * 80)
print("📊 CLAWBACK EMPLOYEES vs OTHERS")
print("=" * 80)

claw = ref_df[ref_df['Clawback 20%'] > 0]
no_claw = ref_df[ref_df['Clawback 20%'] == 0]

print(f"\nWith Clawback ({len(claw)} employees):")
print(f"  - Max Final Amount: ₹{claw['Grand Incentive Total -Capped Rs-80000/-'].max():,.0f}")
print(f"  - Average Final Amount: ₹{claw['Grand Incentive Total -Capped Rs-80000/-'].mean():,.0f}")
print(f"  - Total Final Amount: ₹{claw['Grand Incentive Total -Capped Rs-80000/-'].sum():,.0f}")

print(f"\nWithout Clawback ({len(no_claw)} employees):")
print(f"  - Max Final Amount: ₹{no_claw['Grand Incentive Total -Capped Rs-80000/-'].max():,.0f}")
print(f"  - Average Final Amount: ₹{no_claw['Grand Incentive Total -Capped Rs-80000/-'].mean():,.0f}")
print(f"  - Total Final Amount: ₹{no_claw['Grand Incentive Total -Capped Rs-80000/-'].sum():,.0f}")

print(f"\nTotal of both: ₹{(claw['Grand Incentive Total -Capped Rs-80000/-'].sum() + no_claw['Grand Incentive Total -Capped Rs-80000/-'].sum()):,.0f}")
