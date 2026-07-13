import pandas as pd

ref_file = r"c:\Users\Mayank Jain\Downloads\RO Inct - May'26.xlsx"
ref_df = pd.read_excel(ref_file)

print("=" * 80)
print("🔍 ANALYZING GRAND INCENTIVE TOTAL LOGIC")
print("=" * 80)

# Show sample data with all relevant columns
print(f"\nKey columns for analysis:")
cols_to_check = ['Code', 'Name', 'Total Incentive', 'Clawback 20%', 'Grand Incentive Total -Capped Rs-80000/-']
print(ref_df[cols_to_check].head(20).to_string())

# Check if it's simply Total Incentive - Clawback
print(f"\n" + "=" * 80)
print("CHECK: Is Grand Total = Total Incentive - Clawback?")
print("=" * 80)

ref_df['Calculated'] = ref_df['Total Incentive'] - ref_df['Clawback 20%']
ref_df['Match'] = (ref_df['Calculated'] == ref_df['Grand Incentive Total -Capped Rs-80000/-']).astype(int)

print(f"\nMatching: {ref_df['Match'].sum()} / {len(ref_df)}")

if ref_df['Match'].sum() == len(ref_df):
    print("✅ PERFECT MATCH! Formula is: Total Incentive - Clawback 20%")
else:
    # Show mismatches
    mismatches = ref_df[ref_df['Match'] == 0]
    print(f"\n❌ {len(mismatches)} mismatches found")
    print("\nSample mismatches:")
    print(mismatches[['Code', 'Name', 'Total Incentive', 'Clawback 20%', 'Calculated', 'Grand Incentive Total -Capped Rs-80000/-']].head(10).to_string())

# Check if there's any capping at 80000
print(f"\n" + "=" * 80)
print("CHECK: Is there capping at ₹80,000?")
print("=" * 80)

capped = ref_df[ref_df['Grand Incentive Total -Capped Rs-80000/-'] >= 80000]
print(f"\nEmployees at or above ₹80,000: {len(capped)}")

if len(capped) > 0:
    print("\nSample capped employees:")
    print(capped[['Code', 'Name', 'Total Incentive', 'Clawback 20%', 'Calculated', 'Grand Incentive Total -Capped Rs-80000/-']].head(10).to_string())

# Check max value
print(f"\n\nMax Grand Incentive Total: ₹{ref_df['Grand Incentive Total -Capped Rs-80000/-'].max():,.0f}")
print(f"Min Grand Incentive Total: ₹{ref_df['Grand Incentive Total -Capped Rs-80000/-'].min():,.0f}")

# Show statistics
print(f"\n" + "=" * 80)
print("📊 STATISTICS")
print("=" * 80)

print(f"\nTotal Incentive range: ₹{ref_df['Total Incentive'].min():,.0f} to ₹{ref_df['Total Incentive'].max():,.0f}")
print(f"Grand Incentive Total range: ₹{ref_df['Grand Incentive Total -Capped Rs-80000/-'].min():,.0f} to ₹{ref_df['Grand Incentive Total -Capped Rs-80000/-'].max():,.0f}")

print(f"\nTotal Incentive sum: ₹{ref_df['Total Incentive'].sum():,.0f}")
print(f"Total Clawback: ₹{ref_df['Clawback 20%'].sum():,.0f}")
print(f"Total Grand Incentive: ₹{ref_df['Grand Incentive Total -Capped Rs-80000/-'].sum():,.0f}")
print(f"Expected (Total - Clawback): ₹{(ref_df['Total Incentive'].sum() - ref_df['Clawback 20%'].sum()):,.0f}")
