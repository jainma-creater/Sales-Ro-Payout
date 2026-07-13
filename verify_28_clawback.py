import pandas as pd

output_file = r"c:\Users\Mayank Jain\Desktop\sales-ro-payout\backend\output\Payout_Report.xlsx"
output_df = pd.read_excel(output_file)

print("=" * 100)
print("✅ VERIFYING 28 CLAWBACK EMPLOYEES")
print("=" * 100)

clawback_emps = output_df[output_df['Claback'] == 'Yes'].copy()

print(f"\nEmployees with Claback=Yes: {len(clawback_emps)}")
print(f"\nDetails:")
print(clawback_emps[['Employee Code', 'Employee Name', 'Total Inc (₹)', 'Claback', 'Clawback (₹)', 'Final Amount (₹)']].to_string(index=False))

print(f"\n" + "=" * 100)
print("📊 SUMMARY STATISTICS")
print("=" * 100)

# Count employees with Claback
yes_count = (output_df['Claback'] == 'Yes').sum()
no_count = (output_df['Claback'] == 'No').sum()

print(f"\nEmployees with Claback=Yes: {yes_count}")
print(f"Employees with Claback=No: {no_count}")
print(f"Total employees: {len(output_df)}")

print(f"\nClawback Statistics:")
print(f"  Total Inc (Claback=Yes): Rs {clawback_emps['Total Inc (₹)'].sum():,.0f}")
print(f"  Total Clawback (₹): Rs {clawback_emps['Clawback (₹)'].sum():,.0f}")
print(f"  Total Final Amount (Claback=Yes): Rs {clawback_emps['Final Amount (₹)'].sum():,.0f}")

print(f"\nNo-Clawback Statistics:")
no_clawback = output_df[output_df['Claback'] == 'No']
print(f"  Total Inc (Claback=No): Rs {no_clawback['Total Inc (₹)'].sum():,.0f}")
print(f"  Total Final Amount (Claback=No): Rs {no_clawback['Final Amount (₹)'].sum():,.0f}")

print(f"\nGrand Total Final Amount: Rs {output_df['Final Amount (₹)'].sum():,.0f}")
