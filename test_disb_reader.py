import sys
sys.path.insert(0, 'backend')
import pandas as pd
from services.disb_reader import load_disb

# Test the updated disb_reader
disb_path = "Disb Data - May'26 System.xlsx"
try:
    disb_df = load_disb(disb_path)
    
    print("="*80)
    print("UPDATED DISB READER TEST")
    print("="*80)
    print(f"Columns: {disb_df.columns.tolist()}")
    print(f"Shape: {disb_df.shape}")
    print(f"\nFirst 10 rows:")
    print(disb_df.head(10))
    
    print(f"\nTotal disbursement: {disb_df['Total HL Disbursement'].sum():.2f} L")
    print(f"Unique LO_Usernames: {disb_df['LO_Username'].nunique()}")
    
except Exception as e:
    print(f"ERROR: {e}")
    import traceback
    traceback.print_exc()
