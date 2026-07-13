import pandas as pd
from services.ro_reader import load_ro
from services.disb_reader import load_disb
from services.policy_reader import load_policy, get_policy_rate
from utils.date_utils import calculate_mob, get_mob_category

# Load all data
ro_df = load_ro('input/RO -Mayank.xlsx')
disb_df = load_disb('input/Disb Data - May\'26 System.xlsx')
policy_df = load_policy('input/Policy - Sales RO.xlsx')

reference_date = '30-Jul-2026'

print('COMPREHENSIVE DATA CHECK')
print('='*80)

# Check 1: Disbursement amounts vs Policy slabs
print('\n1. CHECKING IF ALL DISBURSEMENT AMOUNTS MATCH POLICY SLABS:')
print('-'*80)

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

disb_copy = disb_df.copy()
disb_copy["Employee_Code"] = disb_copy["LO"].apply(extract_code)
disb_copy = disb_copy[disb_copy["Employee_Code"].notna()].copy()
disb_copy["Employee_Code"] = disb_copy["Employee_Code"].astype(int)

print(f'Total unique employees in disbursement: {len(disb_copy)}')
print(f'Total policy slabs: {len(policy_df)}')
print(f'\nPolicy slabs:')
print(policy_df)

# Check amounts that don't match any slab
no_match = []
for idx, row in disb_copy.iterrows():
    amount = round(row['Total HL Disbursement'], 2)
    applicable = policy_df[(policy_df["From"] <= amount) & (policy_df["To"] >= amount)]
    if applicable.empty:
        no_match.append({
            'LO': row['LO'],
            'Employee_Code': row['Employee_Code'],
            'Amount': row['Total HL Disbursement'],
            'Rounded': amount
        })

if no_match:
    print(f'\n⚠️ FOUND {len(no_match)} EMPLOYEES WITH AMOUNTS NOT MATCHING ANY SLAB:')
    for item in no_match[:10]:  # Show first 10
        print(f"  Code {item['Employee_Code']} ({item['LO']}): {item['Amount']:.5f} → {item['Rounded']:.2f}")
else:
    print(f'\n✅ All disbursement amounts match policy slabs!')

# Check 2: Verify policy rates for key amounts
print('\n' + '='*80)
print('2. CHECKING POLICY RATES FOR DIFFERENT AMOUNTS:')
print('-'*80)

test_amounts = [10.0, 14.99, 15.0, 19.99, 19.99949, 20.0, 24.99, 25.0, 50.0, 75.0]

for amount in test_amounts:
    rate_lt3 = get_policy_rate(amount, '<3 MOB', policy_df)
    rate_gt3 = get_policy_rate(amount, '>3 MOB', policy_df)
    print(f'  {amount:8.5f} Lakh → <3 MOB: {rate_lt3:.4f}, >3 MOB: {rate_gt3:.4f}')

# Check 3: Verify output file
print('\n' + '='*80)
print('3. CHECKING OUTPUT FILE:')
print('-'*80)

output_df = pd.read_excel('output/Payout_Report.xlsx')
print(f'Total rows in output: {len(output_df)}')
print(f'Employees with payout > 0: {(output_df["Payout (₹)"] > 0).sum()}')
print(f'Employees with payout = 0: {(output_df["Payout (₹)"] == 0).sum()}')
print(f'Total payout: ₹{output_df["Payout (₹)"].sum():,.0f}')

# Check 4: Verify some sample calculations
print('\n' + '='*80)
print('4. SPOT CHECKING CALCULATIONS:')
print('-'*80)

# Get a few employees with payouts
sample = output_df[output_df["Payout (₹)"] > 0].head(5)
for idx, row in sample.iterrows():
    code = row['LO Code']
    disb = row['Total HL Disb (Lakh)']
    mob = row['MOB (Months)']
    mob_cat = row['MOB Category']
    payout = row['Payout (₹)']
    
    expected_rate = get_policy_rate(disb, mob_cat, policy_df)
    expected_payout = int(disb * expected_rate * 100000)
    
    match = "✓" if expected_payout == payout else "✗"
    print(f'{match} Code {code}: {disb:.2f}L × {expected_rate:.4f} = ₹{expected_payout:,} (got ₹{payout:,})')

# Check 5: Look for any anomalies
print('\n' + '='*80)
print('5. CHECKING FOR ANOMALIES:')
print('-'*80)

# Find employees with high disbursement but 0 payout
anomaly_1 = output_df[(output_df['Total HL Disb (Lakh)'] > 0) & (output_df['Payout (₹)'] == 0)]
if len(anomaly_1) > 0:
    print(f'⚠️ Found {len(anomaly_1)} employees with disbursement but 0 payout:')
    print(anomaly_1[['LO Code', 'LO Name', 'Total HL Disb (Lakh)', 'MOB Category', 'Payout (₹)']].head(10))
else:
    print('✅ No anomalies found (all employees with disbursement have payouts)')

print('\n' + '='*80)
print('SUMMARY: Data check complete!')
print('='*80)
