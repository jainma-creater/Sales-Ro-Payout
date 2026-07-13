import pandas as pd
from services.ro_reader import load_ro
from services.disb_reader import load_disb
from services.policy_reader import load_policy
from services.payout_engine import calculate_payout
from utils.date_utils import calculate_mob

# Load all data
ro_df = load_ro('input/RO -Mayank.xlsx')
disb_df = load_disb('input/Disb Data - May\'26 System.xlsx')
policy_df = load_policy('input/Policy - Sales RO.xlsx')

reference_date = '30-Jul-2026'

print('TRACING PAYOUT CALCULATION FOR EMPLOYEE 3285')
print('='*70)

# Extract code function (from payout_engine)
def extract_code(lo_value):
    lo_str = str(lo_value).strip()
    parts = lo_str.split("_")
    try:
        return int(parts[0])
    except ValueError:
        pass
    if len(parts) > 1:
        try:
            return int(parts[-1])
        except ValueError:
            pass
    import re
    numbers = re.findall(r'\d+', lo_str)
    if numbers:
        try:
            return int(numbers[0])
        except ValueError:
            pass
    return None

# Test extraction
print('\n1. CODE EXTRACTION:')
print(f'   "3285_arun" → {extract_code("3285_arun")} ✓')

# Prepare disb data
disb_copy = disb_df.copy()
disb_copy["Employee_Code"] = disb_copy["LO"].apply(extract_code)
disb_copy = disb_copy[disb_copy["Employee_Code"].notna()].copy()
disb_copy["Employee_Code"] = disb_copy["Employee_Code"].astype(int)

print(f'\n2. DISBURSEMENT DATA FOR CODE 3285:')
arun_disb = disb_copy[disb_copy["Employee_Code"] == 3285]
print(arun_disb)

print(f'\n3. RO DATA FOR CODE 3285:')
arun_ro = ro_df[ro_df["Code"] == 3285]
print(arun_ro)

print(f'\n4. CALCULATING MOB:')
mob = calculate_mob(str(arun_ro['DOJ'].values[0]), reference_date)
print(f'   DOJ: {arun_ro["DOJ"].values[0]}')
print(f'   Reference Date: {reference_date}')
print(f'   MOB: {mob} months ✓')

print(f'\n5. FINAL PAYOUT CALCULATION:')
if len(arun_disb) > 0 and len(arun_ro) > 0:
    disb_amount = arun_disb['Total HL Disbursement'].values[0]
    print(f'   Disbursement: {disb_amount:.5f} Lakh')
    print(f'   MOB: {mob} (Category: >3 MOB)')
    print(f'   Policy Rate for {disb_amount:.2f} Lakh in >3 MOB: should be 0.003')
    expected_payout = disb_amount * 0.003
    print(f'   Expected Payout: {disb_amount:.5f} * 0.003 = {expected_payout:.5f} Lakh = ₹{int(expected_payout * 100000):,}')
else:
    print('   ERROR: Data not found!')

print(f'\n6. ACTUAL OUTPUT FROM SYSTEM:')
output_df = calculate_payout(ro_df, disb_df, policy_df, reference_date)
actual_output = output_df[output_df['Employee Code'] == 3285]
print(actual_output)
