import pandas as pd

ref_file = r"c:\Users\Mayank Jain\Downloads\RO Inct - May'26.xlsx"
output_file = r"c:\Users\Mayank Jain\Desktop\sales-ro-payout\backend\output\Payout_Report.xlsx"

ref_df = pd.read_excel(ref_file)
output_df = pd.read_excel(output_file)

print("=" * 100)
print("🔍 FINDING EMPLOYEES WITH TOTAL INC VALUES FROM YOUR IMAGES")
print("=" * 100)

# Search for Total Inc = 13989 in both files
print("\n📍 Employee with Total Inc = 13989:")
ref_13989 = ref_df[ref_df['Total Incentive'] == 13989]
out_13989 = output_df[output_df['Total Inc (₹)'] == 13989]

print("\nReference file:")
if len(ref_13989) > 0:
    row = ref_13989.iloc[0]
    print(f"  Code: {row['Code']}, Name: {row['Name']}")
    print(f"  Total FD: {row['Total FD']}")
    print(f"  Total Incentive: ₹{row['Total Incentive']:,.0f}")
    print(f"  Clawback 20%: ₹{row['Clawback 20%']:,.2f}")
    print(f"  Final Amount: ₹{row['Grand Incentive Total -Capped Rs-80000/-']:,.0f}")

print("\nOutput file:")
if len(out_13989) > 0:
    row = out_13989.iloc[0]
    print(f"  Code: {row['Employee Code']}, Name: {row['Employee Name']}")
    print(f"  FD: {row['FD']}")
    print(f"  Total Inc (₹): ₹{row['Total Inc (₹)']:,.0f}")
    print(f"  Claback: {row['Claback']}")
    print(f"  Clawback (₹): ₹{row['Clawback (₹)']:,.0f}")
    print(f"  Final Amount (₹): ₹{row['Final Amount (₹)']:,.0f}")

# Search for Total Inc = 26547 in both files
print("\n" + "=" * 100)
print("📍 Employee with Total Inc = 26547:")
ref_26547 = ref_df[ref_df['Total Incentive'] == 26547]
out_26547 = output_df[output_df['Total Inc (₹)'] == 26547]

print("\nReference file:")
if len(ref_26547) > 0:
    row = ref_26547.iloc[0]
    print(f"  Code: {row['Code']}, Name: {row['Name']}")
    print(f"  Total FD: {row['Total FD']}")
    print(f"  Total Incentive: ₹{row['Total Incentive']:,.0f}")
    print(f"  Clawback 20%: ₹{row['Clawback 20%']:,.2f}")
    print(f"  Final Amount: ₹{row['Grand Incentive Total -Capped Rs-80000/-']:,.0f}")
else:
    print(f"  NOT FOUND in reference")

print("\nOutput file:")
if len(out_26547) > 0:
    row = out_26547.iloc[0]
    print(f"  Code: {row['Employee Code']}, Name: {row['Employee Name']}")
    print(f"  FD: {row['FD']}")
    print(f"  Total Inc (₹): ₹{row['Total Inc (₹)']:,.0f}")
    print(f"  Claback: {row['Claback']}")
    print(f"  Clawback (₹): ₹{row['Clawback (₹)']:,.0f}")
    print(f"  Final Amount (₹): ₹{row['Final Amount (₹)']:,.0f}")
else:
    print(f"  NOT FOUND in output")

# Try close values
print("\n" + "=" * 100)
print("🔎 Searching for close values to 26547:")
close_vals = output_df[(output_df['Total Inc (₹)'] >= 26000) & (output_df['Total Inc (₹)'] <= 27000)]
print(f"Found {len(close_vals)} employees with Total Inc between ₹26000-27000")
if len(close_vals) > 0:
    print("\nFirst 5:")
    print(close_vals[['Employee Code', 'Employee Name', 'FD', 'Claback', 'Total Inc (₹)', 'Clawback (₹)', 'Final Amount (₹)']].head(5).to_string(index=False))
