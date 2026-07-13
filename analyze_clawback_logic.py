import pandas as pd

ref_file = r"c:\Users\Mayank Jain\Downloads\RO Inct - May'26.xlsx"
ref_df = pd.read_excel(ref_file)

print("=" * 100)
print("🔍 ANALYZING CLAWBACK LOGIC FROM REFERENCE FILE")
print("=" * 100)

# Find all employees with clawback
with_claw = ref_df[ref_df['Clawback 20%'] > 0].copy()
no_claw = ref_df[ref_df['Clawback 20%'] == 0].copy()

print(f"\n📊 CLAWBACK SUMMARY:")
print(f"  Employees WITH Clawback: {len(with_claw)}")
print(f"  Employees WITHOUT Clawback: {len(no_claw)}")

print(f"\n" + "=" * 100)
print("🔴 EMPLOYEES WITH CLAWBACK (Details)")
print("=" * 100)

clawback_cols = ['Code', 'Name', 'Total FD', 'Total Incentive', 'Clawback 20%', 
                 'Grand Incentive Total -Capped Rs-80000/-', '1st Time Bounce']

print("\n" + with_claw[clawback_cols].to_string(index=False))

print(f"\n" + "=" * 100)
print("🔍 PATTERN ANALYSIS")
print("=" * 100)

print("\nChecking FD counts for clawback employees:")
print(with_claw[['Code', 'Name', 'Total FD', '1st Time Bounce', 'Clawback 20%']].to_string(index=False))

print("\nChecking if clawback condition is:")
print("  - Total FD value:")
fd_values = with_claw['Total FD'].unique()
print(f"    {fd_values}")

print("\n  - 1st Time Bounce status:")
bounce_status = with_claw['1st Time Bounce'].unique()
print(f"    {bounce_status}")

print("\n  - Clawback calculation (as % of Total Incentive):")
for idx, row in with_claw.iterrows():
    clawback_pct = (row['Clawback 20%'] / row['Total Incentive']) * 100 if row['Total Incentive'] > 0 else 0
    print(f"    {row['Name'][:30]:30s}: {clawback_pct:.1f}% clawback")

print("\n" + "=" * 100)
print("✅ CLAWBACK LOGIC FORMULA")
print("=" * 100)

print("\nFormula appears to be:")
print("  IF 1st Time Bounce = 'YES' THEN")
print("    Clawback 20% = Total Incentive * 0.20")
print("  ELSE")
print("    Clawback 20% = 0")
print("\nGrand Total = Total Incentive - Clawback 20%")

print("\n" + "=" * 100)
print("❓ CHECKING CLAWBACK TRIGGER")
print("=" * 100)

# Check all 1st Time Bounce values
print("\nAll unique '1st Time Bounce' values in file:")
print(ref_df['1st Time Bounce'].unique())

print(f"\nCount by 1st Time Bounce:")
print(ref_df['1st Time Bounce'].value_counts())

print("\n" + "=" * 100)
print("📋 CLAWBACK EMPLOYEES FULL DETAILS")
print("=" * 100)

for idx, row in with_claw.iterrows():
    print(f"\n{row['Code']} - {row['Name']}:")
    print(f"  Total FD: {row['Total FD']}")
    print(f"  1st Time Bounce: {row['1st Time Bounce']}")
    print(f"  Total Incentive: ₹{row['Total Incentive']:,.0f}")
    print(f"  Clawback 20%: ₹{row['Clawback 20%']:,.2f}")
    print(f"  Final Amount: ₹{row['Grand Incentive Total -Capped Rs-80000/-']:,.0f}")
    if row['Total Incentive'] > 0:
        clawback_pct = (row['Clawback 20%'] / row['Total Incentive']) * 100
        print(f"  Clawback % of Total: {clawback_pct:.1f}%")
