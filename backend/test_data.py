"""
Test script to validate and process the training data
"""
import sys
sys.path.insert(0, '.')

import pandas as pd
from datetime import datetime
from services.ro_reader import load_ro
from services.disb_reader import load_disb
from services.policy_reader import load_policy
from services.payout_engine import calculate_payout
from services.excel_export import export_payout_report
from utils.validator import ValidationError

def test_data_processing():
    """Test data processing with provided files"""
    
    print("=" * 60)
    print("SALES RO PAYOUT CALCULATOR - DATA PROCESSING TEST")
    print("=" * 60)
    
    # File paths
    ro_file = "input/RO -Mayank.xlsx"
    policy_file = "input/Policy - Sales RO.xlsx"
    disb_file = "input/Disb Data - May'26 System.xlsx"
    reference_date = "31-May-2026"
    
    try:
        # Step 1: Load RO Master
        print("\n[STEP 1] Loading RO Master File...")
        ro_df = load_ro(ro_file)
        print(f"✓ RO Master loaded: {len(ro_df)} employees")
        print("\nRO Master Data:")
        print(ro_df.to_string())
        
        # Step 2: Load Policy
        print("\n[STEP 2] Loading Policy File...")
        policy_df = load_policy(policy_file)
        print(f"✓ Policy loaded: {len(policy_df)} slabs")
        print("\nPolicy Data:")
        print(policy_df.to_string())
        
        # Step 3: Load Disbursement
        print("\n[STEP 3] Loading Disbursement File...")
        disb_df = load_disb(disb_file)
        print(f"✓ Disbursement loaded: {len(disb_df)} records after filtering HL zone")
        print("\nDisbursement Data (HL Zone Only):")
        print(disb_df.to_string())
        
        # Step 4: Calculate Payout
        print("\n[STEP 4] Calculating Payout...")
        print(f"Reference Date: {reference_date}")
        payout_df = calculate_payout(ro_df, disb_df, policy_df, reference_date)
        print(f"✓ Payout calculated for {len(payout_df)} employees")
        
        print("\nPayout Report:")
        print(payout_df.to_string())
        
        # Step 5: Export to Excel
        print("\n[STEP 5] Exporting Report...")
        output_file = export_payout_report(payout_df, "output/Payout_Report.xlsx")
        print(f"✓ Report exported to: {output_file}")
        
        # Summary
        print("\n" + "=" * 60)
        print("SUMMARY")
        print("=" * 60)
        print(f"Total Employees Processed: {len(payout_df)}")
        print(f"Total Disbursements: ₹{payout_df['Total HL Disbursement'].sum():.2f} Lakh")
        print(f"Total Payout: ₹{payout_df['Payout'].sum():.2f} Lakh")
        
        # Employee Details
        print("\nEmployee Details:")
        for idx, row in payout_df.iterrows():
            print(f"\n  {row['Employee Name']} (Code: {row['Employee Code']})")
            print(f"    DOJ: {row['DOJ']}")
            print(f"    MOB: {row['MOB']} months ({row['MOB Category']})")
            print(f"    Total HL Disbursement: ₹{row['Total HL Disbursement']:.2f} Lakh")
            print(f"    Payout: ₹{row['Payout']:.2f} Lakh")
        
        print("\n" + "=" * 60)
        print("✓ DATA PROCESSING COMPLETED SUCCESSFULLY!")
        print("=" * 60)
        
    except ValidationError as ve:
        print(f"\n✗ VALIDATION ERROR: {ve}")
        return False
    except FileNotFoundError as fe:
        print(f"\n✗ FILE NOT FOUND: {fe}")
        return False
    except Exception as e:
        print(f"\n✗ ERROR: {e}")
        import traceback
        traceback.print_exc()
        return False
    
    return True

if __name__ == "__main__":
    success = test_data_processing()
    sys.exit(0 if success else 1)
