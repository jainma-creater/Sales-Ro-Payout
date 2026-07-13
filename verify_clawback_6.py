import pandas as pd

output_file = r"c:\Users\Mayank Jain\Desktop\sales-ro-payout\backend\output\Payout_Report.xlsx"
ref_file = r"c:\Users\Mayank Jain\Downloads\RO Inct - May'26.xlsx"

output_df = pd.read_excel(output_file)
ref_df = pd.read_excel(ref_file)

print("=" * 100)
print("✅ VERIFICATION: CLAWBACK EMPLOYEES")
print("=" * 100)

# Get clawback employees from both files
output_claw = output_df[output_df['Claback'] == 'Yes'].copy()
ref_claw = ref_df[ref_df['Clawback 20%'] > 0].copy()

print(f"\nOutput file clawback employees: {len(output_claw)}")
print(f"Reference file clawback employees: {len(ref_claw)}")

print(f"\n" + "=" * 100)
print("📊 CLAWBACK EMPLOYEES COMPARISON")
print("=" * 100)

print(f"\n{'Code':>6} {'Name':<30} {'Ref Total Inc':>15} {'My Total Inc':>15} {'Ref Final':>15} {'My Final':>15} {'Match':>8}")
print("-" * 100)

for idx, out_row in output_claw.iterrows():
    code = int(out_row['Employee Code'])
    name = out_row['Employee Name'][:28]
    ref_row = ref_df[ref_df['Code'] == code]
    
    if len(ref_row) > 0:
        ref_row = ref_row.iloc[0]
        ref_inc = ref_row['Total Incentive']
        my_inc = out_row['Total Inc (₹)']
        ref_final = ref_row['Grand Incentive Total -Capped Rs-80000/-']
        my_final = out_row['Final Amount (₹)']
        
        match = "✅" if (abs(ref_inc - my_inc) < 1 and abs(ref_final - my_final) < 10) else "❌"
        print(f"{code:>6} {name:<30} {ref_inc:>15,.0f} {my_inc:>15,.0f} {ref_final:>15,.0f} {my_final:>15,.0f} {match:>8}")

print(f"\n" + "=" * 100)
print("✅ TOTALS VERIFICATION")
print("=" * 100)

print(f"\nReference Total Clawback: ₹{ref_claw['Clawback 20%'].sum():,.2f}")
print(f"My Total Clawback: ₹{output_claw['Clawback (₹)'].sum():,.0f}")

print(f"\nReference Total Final Amount (clawback employees): ₹{ref_claw['Grand Incentive Total -Capped Rs-80000/-'].sum():,.0f}")
print(f"My Total Final Amount (clawback employees): ₹{output_claw['Final Amount (₹)'].sum():,.0f}")

print(f"\nReference Grand Total (all employees): ₹{ref_df['Grand Incentive Total -Capped Rs-80000/-'].sum():,.0f}")
no_claw = output_df[output_df['Claback'] == 'No']
my_grand_total = no_claw['Final Amount (₹)'].sum() + output_claw['Final Amount (₹)'].sum()
print(f"My Grand Total (all employees): ₹{my_grand_total:,.0f}")
