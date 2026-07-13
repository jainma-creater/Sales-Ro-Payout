import pandas as pd

ref_file = r"c:\Users\Mayank Jain\Downloads\RO Inct - May'26.xlsx"
ref_df = pd.read_excel(ref_file)

print("=" * 100)
print("🔍 CHECKING 1ST TIME BOUNCE FOR FD=2-4 EMPLOYEES")
print("=" * 100)

# Get employees with FD 2-4
fd_range = ref_df[(ref_df['Total FD'] >= 2) & (ref_df['Total FD'] <= 4)].copy()

print(f"\nTotal employees with 2≤FD≤4: {len(fd_range)}")

# Group by 1st Time Bounce status
print("\nGrouped by 1st Time Bounce:")
for bounce_val in ['Yes', 'NO']:
    bounce_group = fd_range[fd_range['1st Time Bounce'] == bounce_val]
    claw_yes = (bounce_group['Clawback 20%'] > 0).sum()
    claw_no = (bounce_group['Clawback 20%'] == 0).sum()
    print(f"\n  {bounce_val}: {len(bounce_group)} employees")
    print(f"    - With clawback: {claw_yes}")
    print(f"    - Without clawback: {claw_no}")

# Check specific employee
print(f"\n" + "=" * 100)
print("📍 EMPLOYEE 1201 - ASHUTOSH SOLANKI")
print("=" * 100)

emp_1201 = ref_df[ref_df['Code'] == 1201]
if len(emp_1201) > 0:
    row = emp_1201.iloc[0]
    print(f"\n  Total FD: {row['Total FD']}")
    print(f"  1st Time Bounce: {row['1st Time Bounce']}")
    print(f"  Clawback 20%: ₹{row['Clawback 20%']:,.2f}")
    print(f"  Final Amount: ₹{row['Grand Incentive Total -Capped Rs-80000/-']:,.0f}")

# Show the formula
print(f"\n" + "=" * 100)
print("✅ CORRECT CLAWBACK LOGIC")
print("=" * 100)

print("\nFormula:")
print("  IF (2 ≤ Total FD ≤ 4) AND (1st Time Bounce = 'Yes') THEN")
print("    Clawback 20% = Total Incentive * 0.20")
print("  ELSE")
print("    Clawback 20% = 0")
print("\n  Final Amount = Total Incentive - Clawback 20%")
