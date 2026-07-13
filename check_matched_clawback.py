import pandas as pd
import sys
sys.path.insert(0, 'backend')

output_file = r"c:\Users\Mayank Jain\Desktop\sales-ro-payout\backend\output\Payout_Report.xlsx"
output_df = pd.read_excel(output_file)

print("=" * 100)
print("🔍 CHECKING MATCHED vs UNMATCHED EMPLOYEES")
print("=" * 100)

# Check which employees have NaN in optional fields (indicates no match)
output_df['Is_Matched'] = output_df['Status'].notna()

print(f"\nTotal Employees: {len(output_df)}")
print(f"Matched (found in RO): {output_df['Is_Matched'].sum()}")
print(f"Unmatched (NOT found in RO): {(~output_df['Is_Matched']).sum()}")

print(f"\n" + "=" * 100)
print("📋 CLAWBACK STATUS BY MATCH TYPE")
print("=" * 100)

# Clawback breakdown
print(f"\nMatched employees with Claback=Yes: {output_df[output_df['Is_Matched'] & (output_df['Claback'] == 'Yes')].shape[0]}")
print(f"Matched employees with Claback=NO: {output_df[output_df['Is_Matched'] & (output_df['Claback'] == 'NO')].shape[0]}")
print(f"\nUnmatched employees with Claback=Yes: {output_df[~output_df['Is_Matched'] & (output_df['Claback'] == 'Yes')].shape[0]}")
print(f"Unmatched employees with Claback=NO: {output_df[~output_df['Is_Matched'] & (output_df['Claback'] == 'NO')].shape[0]}")

# Show sample of unmatched with FD=2-4
print(f"\n" + "=" * 100)
print("⚠️  UNMATCHED EMPLOYEES (NOT IN RO MASTER) WITH 2≤FD≤4")
print("=" * 100)

unmatched_with_fd = output_df[~output_df['Is_Matched'] & (output_df['FD'] >= 2) & (output_df['FD'] <= 4)]
print(f"\nCount: {len(unmatched_with_fd)}")

if len(unmatched_with_fd) > 0:
    print("\nSample (first 10):")
    print(unmatched_with_fd[['Employee Code', 'Employee Name', 'FD', 'Claback', 'Total Inc (₹)', 'Clawback (₹)', 'Final Amount (₹)']].head(10).to_string(index=False))

# Show matched with FD=2-4 and Claback=Yes
print(f"\n" + "=" * 100)
print("✅ MATCHED EMPLOYEES (IN RO MASTER) WITH CLABACK=YES")
print("=" * 100)

matched_with_claw = output_df[output_df['Is_Matched'] & (output_df['Claback'] == 'Yes')]
print(f"\nCount: {len(matched_with_claw)}")
print("\nSample (first 10):")
print(matched_with_claw[['Employee Code', 'Employee Name', 'FD', 'Claback', 'Total Inc (₹)', 'Clawback (₹)', 'Final Amount (₹)']].head(10).to_string(index=False))
