import pandas as pd

# Try to load the reference file
try:
    # Check if file is in Downloads or Desktop
    ref_file = r"c:\Users\Mayank Jain\Downloads\RO Inct - May'26.xlsx"
    ref_df = pd.read_excel(ref_file)
    print("=" * 80)
    print("📋 REFERENCE FILE: RO Inct - May'26.xlsx")
    print("=" * 80)
    
    print(f"\nShape: {ref_df.shape}")
    print(f"\nColumns: {ref_df.columns.tolist()}")
    
    print(f"\n🔍 First 10 rows:")
    print(ref_df.head(10))
    
    # Check for clawback related columns
    clawback_cols = [col for col in ref_df.columns if 'claw' in col.lower() or 'claback' in col.lower() or 'discount' in col.lower()]
    print(f"\n🔍 Clawback/Discount related columns: {clawback_cols}")
    
    if clawback_cols:
        print(f"\nClawback column details:")
        for col in clawback_cols:
            print(f"\n  {col}:")
            print(f"    - Unique values: {ref_df[col].unique()}")
            print(f"    - Sample:")
            print(ref_df[col].head(10).to_string())
    
except FileNotFoundError:
    print(f"❌ File not found: {ref_file}")
    print("\n🔍 Checking other possible locations...")
    
    import os
    for root, dirs, files in os.walk(r"c:\Users\Mayank Jain\Desktop"):
        for file in files:
            if "RO Inct" in file or "ro inct" in file.lower():
                full_path = os.path.join(root, file)
                print(f"Found: {full_path}")
                
                try:
                    df = pd.read_excel(full_path)
                    print(f"\n📋 FILE: {file}")
                    print(f"Columns: {df.columns.tolist()}")
                    print(df.head(10))
                except Exception as e:
                    print(f"Error reading {full_path}: {e}")
