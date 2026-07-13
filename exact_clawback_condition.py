import pandas as pd

ref_df = pd.read_excel(r"c:\Users\Mayank Jain\Downloads\RO Inct - May'26.xlsx")

print("=" * 80)
print("🔍 EXACT CLAWBACK CONDITION")
print("=" * 80)

# Show all employees WITH clawback
print("\nAll employees with Clawback > 0:")
claw = ref_df[ref_df['Clawback 20%'] > 0][['Code', 'Name', 'Total FD', 'April FD Count', 'Total Incentive', 'Clawback 20%']]
print(claw.to_string())

print(f"\n\nPattern in clawback employees:")
print(f"  Total FD values: {claw['Total FD'].tolist()}")
print(f"  April FD Count values: {claw['April FD Count'].tolist()}")

# Check the condition
print(f"\n\nCondition analysis:")
print(f"  All have FD >= 2: {(claw['Total FD'] >= 2).all()}")
print(f"  All have FD = 2: {(claw['Total FD'] == 2).all()}")
print(f"  All have FD <= 4: {(claw['Total FD'] <= 4).all()}")
print(f"  All have 2 <= FD <= 4: {((claw['Total FD'] >= 2) & (claw['Total FD'] <= 4)).all()}")

# Check April FD Count
print(f"\n  All have April FD Count >= 2: {(claw['April FD Count'] >= 2).all()}")
print(f"  All have April FD Count = 2: {(claw['April FD Count'] == 2).all()}")
print(f"  All have 2 <= April FD Count <= 4: {((claw['April FD Count'] >= 2) & (claw['April FD Count'] <= 4)).all()}")

# Check FD Incentive
print(f"\n  FD Incentive values: {ref_df[ref_df['Clawback 20%'] > 0]['FD Incentive'].tolist()}")

# Check if clawback condition might be FD = 2 specifically
print(f"\n" + "=" * 80)
print("🔍 CHECKING: Is condition exactly Total FD = 2?")
print("=" * 80)

exactly_2 = ref_df[ref_df['Total FD'] == 2]
print(f"\nEmployees with Total FD = 2: {len(exactly_2)}")
print(f"  - With Clawback: {(exactly_2['Clawback 20%'] > 0).sum()}")
print(f"  - Without Clawback: {(exactly_2['Clawback 20%'] == 0).sum()}")

# Show some that have FD=2 but no clawback
print(f"\nSample with Total FD = 2 but NO Clawback:")
no_claw = exactly_2[exactly_2['Clawback 20%'] == 0].head(5)
print(no_claw[['Code', 'Name', 'Total FD', 'April FD Count', 'Total Incentive', 'Clawback 20%']].to_string())

# Maybe the condition is based on FD Incentive being 0?
print(f"\n" + "=" * 80)
print("🔍 CHECKING: Is Clawback based on FD Incentive = 0?")
print("=" * 80)

print(f"\nEmployees with FD Incentive = 0:")
fd_inc_zero = ref_df[ref_df['FD Incentive'] == 0]
print(f"  Total: {len(fd_inc_zero)}")
print(f"  - With Clawback: {(fd_inc_zero['Clawback 20%'] > 0).sum()}")

print(f"\n\nAll clawback employees have FD Incentive = 0:")
claw_emp = ref_df[ref_df['Clawback 20%'] > 0]
print(f"  {(claw_emp['FD Incentive'] == 0).all()}")
print(f"  FD Incentive values: {claw_emp['FD Incentive'].tolist()}")

# So the condition might be: Total FD = 2 AND FD Incentive = 0
print(f"\n" + "=" * 80)
print("✅ CLAWBACK CONDITION HYPOTHESIS")
print("=" * 80)

# Test: Total FD = 2 AND FD Incentive = 0
test_cond = ref_df[(ref_df['Total FD'] == 2) & (ref_df['FD Incentive'] == 0)]
print(f"\nIf condition is: Total FD = 2 AND FD Incentive = 0")
print(f"  - Matches: {(test_cond['Clawback 20%'] > 0).sum()} / {len(test_cond)} employees")

# Show the match
matching = test_cond[test_cond['Clawback 20%'] > 0]
print(f"\nMatching employees:")
print(matching[['Code', 'Name', 'Total FD', 'FD Incentive', 'Total Incentive', 'Clawback 20%']].to_string())
