import pandas as pd
import os

# Load FD Data - use actual filename
disb_path = r"c:\Users\Mayank Jain\Desktop\sales-ro-payout\backend\input\Disb Data - May'26 System.xlsx"

print("=" * 80)
print("🔍 CHECKING FD DATA STRUCTURE")
print("=" * 80)

try:
    fd_df = pd.read_excel(disb_path, sheet_name="FD Data")
    print(f"\n📊 FD Data Shape: {fd_df.shape}")
    print(f"\n📋 FD Data Columns: {fd_df.columns.tolist()}")
    print(f"\n🔍 First 10 rows of FD Data:")
    print(fd_df.head(10))
    
    print(f"\n🔍 Data Types:")
    print(fd_df.dtypes)
    
    print(f"\n🔍 Sample 'LO' values from FD Data:")
    print(fd_df['LO'].head(20).tolist())
    
    # Check unique LO values
    print(f"\n📊 Unique LO values in FD Data: {fd_df['LO'].nunique()}")
    print(f"Total FD records: {len(fd_df)}")
    
except Exception as e:
    print(f"❌ Error: {e}")

print("\n" + "=" * 80)
print("🔍 CHECKING RO MASTER")
print("=" * 80)

try:
    ro_path = r"c:\Users\Mayank Jain\Desktop\sales-ro-payout\backend\input\RO -Mayank.xlsx"
    ro_df = pd.read_excel(ro_path)
    print(f"\n📊 RO Master Shape: {ro_df.shape}")
    print(f"\n📋 RO Master Columns: {ro_df.columns.tolist()}")
    print(f"\n🔍 First 5 rows:")
    print(ro_df[['Code', 'Name', 'LO User name']].head())
    
    print(f"\n🔍 Sample 'LO User name' values from RO:")
    print(ro_df['LO User name'].head(20).tolist())
    
except Exception as e:
    print(f"❌ Error: {e}")

print("\n" + "=" * 80)
print("🔍 CHECKING DISB DATA")
print("=" * 80)

try:
    main_df = pd.read_excel(disb_path, sheet_name="Main Data")
    print(f"\n📊 Main Data Shape: {main_df.shape}")
    print(f"\n📋 Main Data Columns: {main_df.columns.tolist()}")
    print(f"\n🔍 First 5 rows:")
    print(main_df.head())
    
    # Filter for HL Zone
    hl_df = main_df[main_df['Zone'].astype(str).str.contains("HL", case=False, na=False)]
    print(f"\n🔍 HL Zone records: {len(hl_df)}")
    print(f"🔍 Sample 'LO' values from HL Zone:")
    print(hl_df['LO'].head(20).tolist())
    
except Exception as e:
    print(f"❌ Error: {e}")

print("\n" + "=" * 80)
print("🔍 MATCHING LO VALUES")
print("=" * 80)

try:
    # Check if FD Data's LO matches RO's LO User name
    fd_lo = set(fd_df['LO'].astype(str).str.lower().str.strip())
    ro_lo = set(ro_df['LO User name'].astype(str).str.lower().str.strip())
    
    matches = fd_lo & ro_lo
    print(f"\n✅ FD LO values that match RO 'LO User name': {len(matches)}")
    print(f"Sample matches: {list(matches)[:5]}")
    
    # Check what doesn't match
    no_match = fd_lo - ro_lo
    print(f"\n❌ FD LO values NOT in RO: {len(no_match)}")
    print(f"Sample non-matches: {list(no_match)[:10]}")
    
except Exception as e:
    print(f"❌ Error: {e}")
