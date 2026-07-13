import sys
sys.path.insert(0, 'backend')

import pandas as pd
from services.ro_reader import load_ro
from services.disb_reader import load_disb
from services.policy_reader import load_policy
from services.payout_engine import calculate_payout
from services.excel_export import export_payout_report

# Load the data
ro_path = "RO -Mayank.xlsx"
policy_path = "Policy - Sales RO.xlsx"
disb_path = "Disb Data - May'26 System.xlsx"

print("="*80)
print("REGENERATING PAYOUT REPORT WITH NEW MATCHING LOGIC")
print("="*80)

print("\n1. Loading RO Master...")
ro_df = load_ro(ro_path)
print(f"   ✅ RO Master loaded: {len(ro_df)} employees")

print("\n2. Loading Policy...")
policy_df = load_policy(policy_path)
print(f"   ✅ Policy loaded: {len(policy_df)} slabs")

print("\n3. Loading Disb Data...")
disb_df = load_disb(disb_path)
print(f"   ✅ Disb Data loaded: {len(disb_df)} employees")
print(f"   Total Disb: {disb_df['Total HL Disbursement'].sum():.2f} L")

print("\n4. Loading FD Data...")
fd_df = pd.read_excel(disb_path, sheet_name="FD Data")
fd_df.columns = [str(col).strip() if isinstance(col, str) else str(col) for col in fd_df.columns]
print(f"   ✅ FD Data loaded: {len(fd_df)} records")

print("\n5. Calculating payout...")
try:
    payout_df = calculate_payout(ro_df, disb_df, policy_df, "30-Apr-2026", fd_df=fd_df)
    print(f"   ✅ Payout calculated: {len(payout_df)} employees")
except Exception as e:
    print(f"   ❌ ERROR: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

print("\n" + "="*80)
print("COMPARISON: NEW vs OLD")
print("="*80)

employees_with_disb = (payout_df['Overall Disb'] > 0).sum()
total_disb = payout_df['Overall Disb'].sum()
total_payout = payout_df['Payout'].sum() * 100000 if 'Payout' in payout_df.columns else payout_df['Payout (₹)'].sum()

print(f"\nEmployees with disbursement data: {employees_with_disb}")
print(f"Total Overall Disb: {total_disb:.2f} L")
print(f"Total Payout (₹): ₹{total_payout:,.0f}")
print(f"Total Payout (L): {(total_payout/100000):.2f} L")

print(f"\nOriginal values:")
print(f"  Disb data (should be 7556.45): {total_disb:.2f} L")
print(f"  Match percentage: {(total_disb / 7556.45 * 100):.1f}%")

if total_disb > 5900:  # Better than before (was 5602.84 = 74.1%)
    print(f"\n✅ IMPROVEMENT: Better matching with new logic!")
else:
    print(f"\n⚠️  Match rate is similar or worse")

print("\n6. Exporting to Excel...")
export_payout_report(payout_df, "backend/output/Payout_Report.xlsx")
print(f"   ✅ Report saved: backend/output/Payout_Report.xlsx")

print("\n" + "="*80)
print("COMPLETE!")
print("="*80)
