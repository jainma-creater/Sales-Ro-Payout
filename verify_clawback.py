import pandas as pd

ref_file = r"c:\Users\Mayank Jain\Downloads\RO Inct - May'26.xlsx"
output_file = r"c:\Users\Mayank Jain\Desktop\sales-ro-payout\backend\output\Payout_Report.xlsx"

ref_df = pd.read_excel(ref_file)
output_df = pd.read_excel(output_file)

print("=" * 100)
print("✅ VERIFYING YOUR EXAMPLES")
print("=" * 100)

# Example 1: Sakthivelavan (Code 1741) - WITH CLAWBACK
print("\n📌 EXAMPLE 1: Sakthivelavan (Code 1741) - WITH CLAWBACK")
print("-" * 100)

ref_1741 = ref_df[ref_df['Code'] == 1741].iloc[0]
out_1741 = output_df[output_df['Employee Code'] == 1741].iloc[0]

print(f"\nReference:")
print(f"  Total Inc: ₹{ref_1741['Total Incentive']:,.0f}")
print(f"  Claback: {ref_1741['1st Time Bounce']}")
print(f"  Clawback 20%: ₹{ref_1741['Clawback 20%']:,.2f}")
print(f"  Final Amount: ₹{ref_1741['Grand Incentive Total -Capped Rs-80000/-']:,.0f}")

print(f"\nMy System:")
print(f"  Total Inc (₹): ₹{out_1741['Total Inc (₹)']:,.0f}")
print(f"  Claback: {out_1741['Claback']}")
print(f"  Clawback (₹): ₹{out_1741['Clawback (₹)']:,.0f}")
print(f"  Final Amount (₹): ₹{out_1741['Final Amount (₹)']:,.0f}")

match_1741 = (abs(out_1741['Final Amount (₹)'] - ref_1741['Grand Incentive Total -Capped Rs-80000/-']) < 1)
print(f"\n{'✅ MATCH' if match_1741 else '❌ MISMATCH'}")

# Example 2: Ashutosh Solanki - WITHOUT CLAWBACK
print("\n" + "=" * 100)
print("📌 EXAMPLE 2: Ashutosh Solanki (Code 1201) - WITHOUT CLAWBACK")
print("-" * 100)

# Find Ashutosh
ref_1201 = ref_df[ref_df['Code'] == 1201]
out_1201 = output_df[output_df['Employee Code'] == 1201]

if len(ref_1201) > 0 and len(out_1201) > 0:
    ref_1201 = ref_1201.iloc[0]
    out_1201 = out_1201.iloc[0]
    
    print(f"\nReference:")
    print(f"  Name: {ref_1201['Name']}")
    print(f"  Total Inc: ₹{ref_1201['Total Incentive']:,.0f}")
    print(f"  Claback: {ref_1201['1st Time Bounce']}")
    print(f"  Clawback 20%: ₹{ref_1201['Clawback 20%']:,.2f}")
    print(f"  Final Amount: ₹{ref_1201['Grand Incentive Total -Capped Rs-80000/-']:,.0f}")
    
    print(f"\nMy System:")
    print(f"  Name: {out_1201['Employee Name']}")
    print(f"  Total Inc (₹): ₹{out_1201['Total Inc (₹)']:,.0f}")
    print(f"  Claback: {out_1201['Claback']}")
    print(f"  Clawback (₹): ₹{out_1201['Clawback (₹)']:,.0f}")
    print(f"  Final Amount (₹): ₹{out_1201['Final Amount (₹)']:,.0f}")
    
    match_1201 = (abs(out_1201['Final Amount (₹)'] - ref_1201['Grand Incentive Total -Capped Rs-80000/-']) < 1)
    print(f"\n{'✅ MATCH' if match_1201 else '❌ MISMATCH'}")
else:
    print("❌ Employee 1201 not found in one or both files")

# Show all 6 clawback employees
print("\n" + "=" * 100)
print("📋 ALL 6 CLAWBACK EMPLOYEES")
print("=" * 100)

clawback_codes = [1741, 2037, 2812, 3332, 4302, 4483]

for code in clawback_codes:
    ref_emp = ref_df[ref_df['Code'] == code]
    out_emp = output_df[output_df['Employee Code'] == code]
    
    if len(ref_emp) > 0 and len(out_emp) > 0:
        ref_emp = ref_emp.iloc[0]
        out_emp = out_emp.iloc[0]
        
        ref_final = ref_emp['Grand Incentive Total -Capped Rs-80000/-']
        out_final = out_emp['Final Amount (₹)']
        match = "✅" if abs(out_final - ref_final) < 1 else "❌"
        
        print(f"{match} {code}: {ref_emp['Name'][:30]:30s} | Ref: ₹{ref_final:>8.0f} | My: ₹{out_final:>8.0f}")
