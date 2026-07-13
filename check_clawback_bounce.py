import pandas as pd

ref_file = r"c:\Users\Mayank Jain\Downloads\RO Inct - May'26.xlsx"
ref_df = pd.read_excel(ref_file)

# Get clawback employees
claw = ref_df[ref_df['Clawback 20%'] > 0]

print("=" * 80)
print("CLAWBACK EMPLOYEES DETAILS")
print("=" * 80)
print(claw[['Code', 'Name', 'Total FD', 'Total Incentive', '1st Time Bounce', 'Clawback 20%']].to_string())

# Check 1st Time Bounce
print(f"\n\n1st Time Bounce values: {claw['1st Time Bounce'].tolist()}")

# So if clawback applies to 1st Time Bounce = 'Yes', then let's test
print(f"\n\nTesting: 2 <= FD <= 4 AND Total Incentive > 0 AND 1st Time Bounce = 'Yes'")
test = ref_df[(ref_df['Total FD'] >= 2) & (ref_df['Total FD'] <= 4) & (ref_df['Total Incentive'] > 0) & (ref_df['1st Time Bounce'] == 'Yes')]
print(f"Employees matching: {len(test)}")
print(f"With Clawback: {(test['Clawback 20%'] > 0).sum()}")

if (test['Clawback 20%'] > 0).all():
    print("\n✅ ALL MATCHING EMPLOYEES HAVE CLAWBACK!")
