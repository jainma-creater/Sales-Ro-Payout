import pandas as pd
import openpyxl

# Read the exported Excel file
output_path = r"c:\Users\Mayank Jain\Desktop\sales-ro-payout\backend\output\Payout_Report.xlsx"

try:
    df = pd.read_excel(output_path)
    
    print("=" * 80)
    print("📋 EXPORTED EXCEL FILE")
    print("=" * 80)
    
    print(f"\nColumns: {df.columns.tolist()}")
    
    print(f"\nFirst 10 rows:")
    print(df.head(10).to_string())
    
    # Check Sakthivelavan
    sak = df[df['Employee Name'].astype(str).str.contains('Sakthivelavan', case=False, na=False)]
    if len(sak) > 0:
        print(f"\n" + "=" * 80)
        print("SAKTHIVELAVAN IN EXCEL")
        print("=" * 80)
        print(sak.to_string())
    
    # Check totals
    print(f"\n" + "=" * 80)
    print("TOTALS")
    print("=" * 80)
    print(f"Total Payout: ₹{df['Payout (₹)'].sum():,.0f}")
    print(f"Total FD Inc: ₹{df['FD Inc (₹)'].sum():,.0f}")
    print(f"Total Inc: ₹{df['Total Inc (₹)'].sum():,.0f}")
    print(f"Total Final Amount: ₹{df['Final Amount (₹)'].sum():,.0f}")
    
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()
