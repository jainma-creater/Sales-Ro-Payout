import pandas as pd

# Load reference
ref_df = pd.read_excel(r"c:\Users\Mayank Jain\Downloads\RO Inct - May'26.xlsx")

print("=" * 80)
print("🔍 ANALYZING CLAWBACK LOGIC FROM REFERENCE")
print("=" * 80)

# Check columns related to incentive and clawback
print(f"\nKey columns:")
print(f"  - Total Incentive")
print(f"  - Clawback 20%")
print(f"  - Grand Incentive Total -Capped Rs-80000/-")

# Show sample data with clawback
print(f"\n" + "=" * 80)
print("📊 SAMPLE DATA - WHERE CLAWBACK IS APPLIED")
print("=" * 80)

with_clawback = ref_df[ref_df['Clawback 20%'] > 0].head(10)
print(with_clawback[['Code', 'Name', 'Total Incentive', 'Clawback 20%', 'Grand Incentive Total -Capped Rs-80000/-']].to_string())

# Calculate if clawback = 20% of Total Incentive
print(f"\n" + "=" * 80)
print("🔍 CLAWBACK CALCULATION CHECK")
print("=" * 80)

with_clawback_calc = ref_df[ref_df['Clawback 20%'] > 0].copy()
with_clawback_calc['Calculated_Clawback'] = with_clawback_calc['Total Incentive'] * 0.20
with_clawback_calc['Match'] = (with_clawback_calc['Clawback 20%'] - with_clawback_calc['Calculated_Clawback']).abs() < 1

print(f"\nIs Clawback = 20% of Total Incentive?")
print(f"  Matches: {with_clawback_calc['Match'].sum()} / {len(with_clawback_calc)}")
print(f"\nSample calculations:")
print(with_clawback_calc[['Code', 'Name', 'Total Incentive', 'Clawback 20%', 'Calculated_Clawback', 'Match']].head(10).to_string())

# Check what condition triggers clawback
print(f"\n" + "=" * 80)
print("🔍 WHAT DETERMINES CLAWBACK?")
print("=" * 80)

# Check FD related columns
print(f"\nChecking FD columns:")
fd_cols = ['April FD Count', 'FD Incentive', 'Apr FD', 'May FD', 'Total FD']
for col in fd_cols:
    if col in ref_df.columns:
        has_clawback = ref_df[ref_df['Clawback 20%'] > 0][col].describe()
        print(f"\n{col} (where Clawback > 0):")
        print(has_clawback)

# Check: Does FD determine clawback?
print(f"\n" + "=" * 80)
print("🔍 CLAWBACK PATTERN ANALYSIS")
print("=" * 80)

ref_df['Has_Clawback'] = ref_df['Clawback 20%'] > 0
ref_df['Has_FD'] = ref_df['Total FD'] > 0

print(f"\nCrosstab: FD vs Clawback")
crosstab = pd.crosstab(ref_df['Has_FD'], ref_df['Has_Clawback'], margins=True)
print(crosstab)

# Check if clawback is applied when FD exists
print(f"\nEmployees with FD: {ref_df['Has_FD'].sum()}")
print(f"Employees with Clawback: {ref_df['Has_Clawback'].sum()}")
print(f"Employees with BOTH FD and Clawback: {((ref_df['Has_FD']) & (ref_df['Has_Clawback'])).sum()}")

# Show some employees with FD but no clawback, and with clawback but no FD
print(f"\n" + "=" * 80)
print("📋 SAMPLE: FD vs Clawback")
print("=" * 80)

print(f"\nWith FD but NO Clawback (first 5):")
no_claw_with_fd = ref_df[(ref_df['Has_FD']) & (~ref_df['Has_Clawback'])].head(5)
print(no_claw_with_fd[['Code', 'Name', 'Total FD', 'Total Incentive', 'Clawback 20%']].to_string())

print(f"\n\nWith Clawback but NO FD (first 5):")
claw_no_fd = ref_df[(ref_df['Has_Clawback']) & (~ref_df['Has_FD'])].head(5)
print(claw_no_fd[['Code', 'Name', 'Total FD', 'Total Incentive', 'Clawback 20%']].to_string())
