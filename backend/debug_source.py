import pandas as pd
import os

# Check the last uploaded files
input_dir = "input"
if os.path.exists(input_dir):
    files = os.listdir(input_dir)
    
    # Look for Disb file
    disb_file = None
    for f in files:
        if 'Disb' in f or 'disb' in f:
            disb_file = os.path.join(input_dir, f)
            break
    
    if disb_file and os.path.exists(disb_file):
        print(f"Loading Disbursement file: {disb_file}")
        disb_df = pd.read_excel(disb_file, sheet_name="Main Data")
        
        # Check for SOURCE (uppercase)
        if "SOURCE" in disb_df.columns:
            print(f"\n✅ SOURCE column found!")
            print(f"\nSOURCE values:")
            print(disb_df["SOURCE"].value_counts())
            
            # Also check Sub SOURCE
            if "Sub SOURCE" in disb_df.columns:
                print(f"\nSub SOURCE values:")
                print(disb_df["Sub SOURCE"].value_counts())
            
            # Show sample records
            print(f"\nSample records with SOURCE:")
            print(disb_df[["LO", "SOURCE", "Sub SOURCE", "Total Disb lka"]].head(20))
        else:
            print("SOURCE column not found!")
