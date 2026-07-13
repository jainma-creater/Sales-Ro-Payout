import pandas as pd

ref_file = r"c:\Users\Mayank Jain\Downloads\RO Inct - May'26.xlsx"
ref_df = pd.read_excel(ref_file)

print("=" * 100)
print("🔴 EMPLOYEES WITH ACTUAL CLAWBACK AMOUNT > 0")
print("=" * 100)

# Get employees with clawback amount > 0
clawback_emps = ref_df[ref_df['Clawback 20%'] > 0][['Code', 'Name', 'Total FD', '1st Time Bounce', 'Total Incentive', 'Clawback 20%', 'Grand Incentive Total -Capped Rs-80000/-']].copy()

print(f"\nEmployees with Clawback > 0: {len(clawback_emps)}")
print(clawback_emps.to_string(index=False))

print("\n" + "=" * 100)
print("📋 EMPLOYEES WITH 1st Time Bounce = YES BUT NO CLAWBACK")
print("=" * 100)

# Get employees with 1st Time Bounce = Yes but clawback = 0
no_claw_emps = ref_df[(ref_df['1st Time Bounce'] == 'Yes') & (ref_df['Clawback 20%'] == 0)][['Code', 'Name', 'Total FD', 'Total Incentive', 'Clawback 20%']].copy()

print(f"\nEmployees with 1st Time Bounce=Yes but Clawback=0: {len(no_claw_emps)}")
print(no_claw_emps.to_string(index=False))

print("\n" + "=" * 100)
print("🔍 PATTERN - Why 6 have clawback but 28 don't?")
print("=" * 100)

print("\nClawback employees FD count distribution:")
print(clawback_emps['Total FD'].value_counts().to_string())

print("\nNo-Clawback employees FD count distribution:")
print(no_claw_emps['Total FD'].value_counts().to_string())

print("\n" + "=" * 100)
print("💡 CLAWBACK MAPPING TO USE")
print("=" * 100)

clawback_codes = clawback_emps['Code'].tolist()
clawback_names = clawback_emps['Name'].tolist()

print(f"\nUse these {len(clawback_codes)} employee codes for clawback:")
print(f"Codes: {clawback_codes}")
print(f"\nOr use these names:")
for idx, name in enumerate(clawback_names):
    print(f"  {clawback_codes[idx]}: {name}")
