import pandas as pd

output_df = pd.read_excel('output/Payout_Report.xlsx')

print('DETAILED ANALYSIS OF ZERO PAYOUTS')
print('='*80)

# Find all with disbursement but 0 payout
anomaly = output_df[(output_df['Total HL Disb (Lakh)'] > 0) & (output_df['Payout (₹)'] == 0)]

print(f'Total employees with disbursement but 0 payout: {len(anomaly)}')
print()

# Group by disbursement amount ranges
print('BREAKDOWN BY DISBURSEMENT AMOUNT:')
print('-'*80)

below_10 = anomaly[anomaly['Total HL Disb (Lakh)'] < 10]
between_10_15 = anomaly[(anomaly['Total HL Disb (Lakh)'] >= 10) & (anomaly['Total HL Disb (Lakh)'] < 15)]
between_15_20 = anomaly[(anomaly['Total HL Disb (Lakh)'] >= 15) & (anomaly['Total HL Disb (Lakh)'] < 20)]
above_20 = anomaly[anomaly['Total HL Disb (Lakh)'] >= 20]

print(f'\n< 10 Lakh: {len(below_10)} employees')
if len(below_10) > 0:
    print(f'  Reason: Below minimum policy slab (starts at 10 Lakh)')
    print(f'  Examples:')
    for idx, row in below_10.head(5).iterrows():
        print(f'    Code {row["LO Code"]}: {row["Total HL Disb (Lakh)"]:.2f}L → ₹0')

print(f'\n10 - 15 Lakh: {len(between_10_15)} employees')
if len(between_10_15) > 0:
    print(f'  Checking MOB category:')
    gt3_mob = between_10_15[between_10_15['MOB Category'] == '>3 MOB']
    lt3_mob = between_10_15[between_10_15['MOB Category'] == '<3 MOB']
    print(f'    >3 MOB: {len(gt3_mob)} (Policy rate: 0.000 = ₹0) ✓')
    print(f'    <3 MOB: {len(lt3_mob)} (Policy rate: 0.001 = should have payout!) ⚠️')
    if len(lt3_mob) > 0:
        print(f'    ⚠️ ERROR: Found {len(lt3_mob)} employees in 10-15L with <3 MOB that should have payout!')
        print(f'    Examples:')
        for idx, row in lt3_mob.head(3).iterrows():
            expected_payout = int(row["Total HL Disb (Lakh)"] * 0.001 * 100000)
            print(f'      Code {row["LO Code"]}: {row["Total HL Disb (Lakh)"]:.2f}L × 0.001 = ₹{expected_payout:,} (got ₹{row["Payout (₹)"]:,})')

print(f'\n15 - 20 Lakh: {len(between_15_20)} employees')
if len(between_15_20) > 0:
    print(f'  Policy rate: 0.002 for all (should ALL have payout!) ⚠️')
    if len(between_15_20) > 0:
        print(f'  ERROR: Found {len(between_15_20)} employees that should have payout!')
        for idx, row in between_15_20.head(5).iterrows():
            mob_cat = row['MOB Category']
            print(f'    Code {row["LO Code"]}: {row["Total HL Disb (Lakh)"]:.2f}L ({mob_cat}) → ₹{row["Payout (₹)"]:,}')

print(f'\n>= 20 Lakh: {len(above_20)} employees')
if len(above_20) > 0:
    print(f'  ERROR: Found {len(above_20)} employees >= 20L with 0 payout! ⚠️')
    for idx, row in above_20.head(5).iterrows():
        mob_cat = row['MOB Category']
        print(f'    Code {row["LO Code"]}: {row["Total HL Disb (Lakh)"]:.2f}L ({mob_cat}) → ₹{row["Payout (₹)"]:,}')

print('\n' + '='*80)
print('SUMMARY:')
print('='*80)
print(f'✓ Policy minimum is 10 Lakh')
print(f'✓ {len(below_10)} employees are below 10 Lakh (correctly get ₹0)')
print(f'✓ {len(between_10_15)} employees in 10-15 range (may be >3 MOB with no payout)')
print(f'? {len(between_15_20)} employees in 15-20 range with 0 payout (INVESTIGATE)')
print(f'? {len(above_20)} employees >= 20 Lakh with 0 payout (INVESTIGATE)')
