"""
Debug script to check actual column names in Excel files
"""
import pandas as pd

print("=" * 60)
print("CHECKING EXCEL FILE COLUMN NAMES")
print("=" * 60)

# Check RO file
print("\n[RO File]")
try:
    ro_df = pd.read_excel("input/RO -Mayank.xlsx")
    print(f"Columns: {list(ro_df.columns)}")
    print(f"First row:\n{ro_df.head(1)}")
except Exception as e:
    print(f"Error: {e}")

# Check Policy file
print("\n[Policy File]")
try:
    policy_df = pd.read_excel("input/Policy - Sales RO.xlsx")
    print(f"Columns: {list(policy_df.columns)}")
    print(f"\nData:\n{policy_df}")
except Exception as e:
    print(f"Error: {e}")

# Check Disbursement file
print("\n[Disbursement File]")
try:
    xls = pd.ExcelFile("input/Disb Data - May'26 System.xlsx")
    print(f"Sheet names: {xls.sheet_names}")
    
    if "Main Data" in xls.sheet_names:
        disb_df = pd.read_excel("input/Disb Data - May'26 System.xlsx", sheet_name="Main Data")
        print(f"Columns: {list(disb_df.columns)}")
        print(f"Shape: {disb_df.shape}")
        print(f"First row:\n{disb_df.head(1)}")
    else:
        print("Main Data sheet not found!")
except Exception as e:
    print(f"Error: {e}")
