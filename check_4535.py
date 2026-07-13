import pandas as pd
import sys
sys.path.insert(0, 'backend')

# Load both files
ref_file = r"c:\Users\Mayank Jain\Downloads\RO Inct - May'26.xlsx"
output_file = r"c:\Users\Mayank Jain\Desktop\sales-ro-payout\backend\output\Payout_Report.xlsx"

ref_df = pd.read_excel(ref_file)
output_df = pd.read_excel(output_file)

print("=" * 100)
print("🔍 CHECKING EMPLOYEE CODE 4535")
print("=" * 100)

# Check reference file
ref_emp = ref_df[ref_df['Code'] == 4535]
if len(ref_emp) > 0:
    print("\n📄 REFERENCE FILE (RO Inct - May'26.xlsx):")
    print("-" * 100)
    for col in ref_emp.columns:
        val = ref_emp[col].values[0]
        print(f"  {col:50s}: {val}")
else:
    print("\n❌ Employee 4535 NOT FOUND in reference file")

# Check output file
output_emp = output_df[output_df['Employee Code'] == 4535]
if len(output_emp) > 0:
    print("\n📋 CURRENT OUTPUT FILE (Payout_Report.xlsx):")
    print("-" * 100)
    for col in output_emp.columns:
        val = output_emp[col].values[0]
        print(f"  {col:50s}: {val}")
else:
    print("\n❌ Employee 4535 NOT FOUND in output file")

# Compare key calculations
print("\n" + "=" * 100)
print("🔍 COMPARISON & CALCULATIONS")
print("=" * 100)

if len(ref_emp) > 0 and len(output_emp) > 0:
    ref_row = ref_emp.iloc[0]
    out_row = output_emp.iloc[0]
    
    # Show key fields
    fields = [
        ('Total Disb', 'Total Disb'),
        ('Incentive Disbursement', 'Incentive Disbursement'),
        ('Disb Incentive', 'Payout (₹)'),
        ('FD Incentive', 'FD Inc (₹)'),
        ('Total Incentive', 'Total Inc (₹)'),
        ('Clawback 20%', 'Clawback (₹)'),
        ('Grand Incentive Total -Capped Rs-80000/-', 'Final Amount (₹)')
    ]
    
    print(f"\n{'Field':<40} {'Reference':>20} {'Output':>20} {'Match':>10}")
    print("-" * 95)
    
    for ref_col, out_col in fields:
        ref_val = ref_row.get(ref_col, 'N/A')
        out_val = out_row.get(out_col, 'N/A')
        
        # Convert to float for comparison
        try:
            ref_num = float(ref_val) if ref_val != 'N/A' else 0
            out_num = float(out_val) if out_val != 'N/A' else 0
            match = "✅" if abs(ref_num - out_num) < 1 else "❌"
        except:
            match = "?"
        
        print(f"{ref_col:<40} {str(ref_val):>20} {str(out_val):>20} {match:>10}")
    
    # Detailed calculation check
    print("\n" + "=" * 100)
    print("📊 DETAILED CALCULATION CHECK")
    print("=" * 100)
    
    print(f"\nReference Calculation:")
    print(f"  Total Disb: {ref_row.get('Total Disb', 0)}")
    print(f"  Incentive Disbursement: {ref_row.get('Incentive Disbursement', 0)}")
    print(f"  Disb Incentive: {ref_row.get('Disb Incentive', 0)}")
    print(f"  FD Incentive: {ref_row.get('FD Incentive', 0)}")
    print(f"  Total Incentive = Disb Incentive + FD Incentive = {ref_row.get('Disb Incentive', 0)} + {ref_row.get('FD Incentive', 0)} = {ref_row.get('Total Incentive', 0)}")
    print(f"  Clawback 20%: {ref_row.get('Clawback 20%', 0)}")
    print(f"  Final = Total - Clawback = {ref_row.get('Total Incentive', 0)} - {ref_row.get('Clawback 20%', 0)} = {ref_row.get('Grand Incentive Total -Capped Rs-80000/-', 0)}")
    
    print(f"\nCurrent Output Calculation:")
    print(f"  Payout (₹): {out_row.get('Payout (₹)', 0)}")
    print(f"  FD Inc (₹): {out_row.get('FD Inc (₹)', 0)}")
    print(f"  Total Inc (₹) = Payout + FD Inc = {out_row.get('Payout (₹)', 0)} + {out_row.get('FD Inc (₹)', 0)} = {out_row.get('Total Inc (₹)', 0)}")
    print(f"  Clawback (₹): {out_row.get('Clawback (₹)', 0)}")
    print(f"  Final Amount (₹) = Total Inc - Clawback = {out_row.get('Total Inc (₹)', 0)} - {out_row.get('Clawback (₹)', 0)} = {out_row.get('Final Amount (₹)', 0)}")
