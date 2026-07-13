import requests
import os
from datetime import datetime

BASE_URL = "http://localhost:5000"

# File paths
ro_file = "input/RO -Mayank.xlsx"
policy_file = "input/Policy - Sales RO.xlsx"
disb_file = "input/Disb Data - May'26 System.xlsx"
reference_date = "2026-07-30"

print("Testing API Calculate Endpoint...")
print("="*70)

# Prepare files
files = {
    'ro_file': open(ro_file, 'rb'),
    'policy_file': open(policy_file, 'rb'),
    'disb_file': open(disb_file, 'rb'),
}

data = {
    'reference_date': reference_date
}

try:
    # Call calculate API
    response = requests.post(f"{BASE_URL}/api/calculate", files=files, data=data)
    print(f"Response Status: {response.status_code}")
    print(f"Response Body: {response.json()}")
    
    # Try to download the report
    if response.status_code == 200:
        print("\n✅ Calculate API Success! Now downloading...")
        download_response = requests.get(f"{BASE_URL}/api/download")
        print(f"Download Status: {download_response.status_code}")
        
        if download_response.status_code == 200:
            print(f"Downloaded file size: {len(download_response.content)} bytes")
            
            # Read the downloaded Excel file
            import pandas as pd
            from io import BytesIO
            
            excel_file = BytesIO(download_response.content)
            df = pd.read_excel(excel_file)
            
            print(f"\nDataFrame Info:")
            print(f"  Total rows: {len(df)}")
            print(f"  Non-zero payouts: {(df['Payout'] > 0).sum()}")
            print(f"  Total payout: {df['Payout'].sum():.2f} Lakh")
            print(f"\nTop 5 payouts:")
            print(df.nlargest(5, 'Payout')[['LO Code', 'LO Name', 'Payout']])
        else:
            print(f"❌ Download failed: {download_response.text}")
    else:
        print(f"❌ Calculate API failed: {response.text}")

except Exception as e:
    print(f"❌ Error: {str(e)}")
    import traceback
    traceback.print_exc()

finally:
    # Close files
    for f in files.values():
        f.close()
