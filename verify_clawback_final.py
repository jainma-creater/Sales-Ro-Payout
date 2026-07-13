import pandas as pd

ref_df = pd.read_excel(r"c:\Users\Mayank Jain\Downloads\RO Inct - May'26.xlsx")

print("=" * 80)
print("✅ CLAWBACK CONDITION VERIFICATION")
print("=" * 80)

# Test condition: 2 <= Total FD <= 4 AND Total Incentive > 0
test_cond = ref_df[(ref_df['Total FD'] >= 2) & (ref_df['Total FD'] <= 4) & (ref_df['Total Incentive'] > 0)]

print(f"\nCondition: 2 <= Total FD <= 4 AND Total Incentive > 0")
print(f"  - Employees matching: {len(test_cond)}")
print(f"  - With Clawback: {(test_cond['Clawback 20%'] > 0).sum()}")

# But there are only 6 with actual clawback, so need to find what differentiates them
claw_emp = ref_df[ref_df['Clawback 20%'] > 0]

# Check other differences
print(f"\n" + "=" * 80)
print("🔍 CHECKING OTHER COLUMNS FOR CLAWBACK EMPLOYEES")
print("=" * 80)

# Check bounce related
print(f"\nBounce status (1st Time Bounce):")
print(f"  Clawback employees: {claw_emp['1st Time Bounce'].unique()}")
no_claw = test_cond[test_cond['Clawback 20%'] == 0]
print(f"  No clawback employees: {no_claw['1st Time Bounce'].unique()[:5]}")

# Show detailed comparison
print(f"\n" + "=" * 80)
print("📊 DETAILED COMPARISON: CLAWBACK vs NO CLAWBACK")
print("=" * 80)

print(f"\nCLAWBACK EMPLOYEES (all columns):")
for col in ref_df.columns:
    if col not in ['Code', 'Name', 'Branch', 'Region']:
        print(f"\n{col}:")
        print(f"  Values: {claw_emp[col].unique()}")

# Maybe it's simpler - just those with FD that qualify (based on calculation)?
# Let's check if the pattern is simply: they are in both April and May
print(f"\n" + "=" * 80)
print("🔍 CHECKING APRIL & MAY FD")
print("=" * 80)

print(f"\nClawback employees - Apr FD + May FD columns:")
print(claw_emp[['Code', 'Name', 'Apr FD', 'May FD', 'Total FD', 'April FD Count']].to_string())

# Actually, let me check if clawback is based on "1st Time Bounce"
print(f"\n" + "=" * 80)
print("✅ CHECKING: 1st Time Bounce")
print("=" * 80)

print(f"\nClawback employees - 1st Time Bounce:")
print(claw_emp['1st Time Bounce'].unique())

bounce_cond = test_cond[test_cond['1st Time Bounce'] > 0]
print(f"\nEmployees with 2-4 FD, >0 Incentive, AND 1st Time Bounce > 0:")
print(f"  - Count: {len(bounce_cond)}")
print(f"  - With Clawback: {(bounce_cond['Clawback 20%'] > 0).sum()}")

if (bounce_cond['Clawback 20%'] > 0).all():
    print(f"  ✅ ALL have clawback!")
else:
    print(f"  ❌ Not all have clawback")
    without = bounce_cond[bounce_cond['Clawback 20%'] == 0]
    print(f"\nWithout clawback:")
    print(without[['Code', 'Name', '1st Time Bounce', 'Total Incentive', 'Clawback 20%']].head())

print(f"\nExact match test:")
print(f"1st Time Bounce in clawback employees: {claw_emp['1st Time Bounce'].tolist()}")
