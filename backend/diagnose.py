import pandas as pd
import glob, os

# Read the latest output to see what the intermediate values were
output_f = sorted(glob.glob('output/Payout_Report*.xlsx'), key=os.path.getmtime)[-1]

# This output file was created AFTER going through the full pipeline
# The values in it tell us what the pipeline received

df_out = pd.read_excel(output_f)

print('ANALYSIS: What the pipeline received')
print('='*80)
print()

# Code 48 - this is a known good employee
code48 = df_out[df_out['Code']==48].iloc[0]

print('Code 48 (known reference: Self 1.75, Payout should be 4438):')
print(f'  Disbursement Self (shown): {code48["Disbursement Self"]}')
print(f'  Disb Incentive (shown): {code48["Disb Incentive"]}')
print()

# The export function divides disbursement cols by 100,000
# So if exported value is 1.751110e-05, then original in system was:
original_self = code48["Disbursement Self"] * 100_000
print(f'  Original value in pipeline: {original_self}')
print(f'  Expected value: 175,000 (if disb file was 1.75 lakhs)')
print(f'  Match: {"YES" if abs(original_self - 175000) < 1000 else "NO"}')
print()

# If original was ~1.75, it means disb file was 1.75 in RUPEES (standard format)
# If original was ~175000, it means disb file was 1.75 in LAKHS (summary format, already multiplied)

if original_self < 10:
    print('DIAGNOSIS: Values are in RUPEES')
    print('  → Disb file is being loaded as STANDARD format (LO+ZONE)')
    print('  → Values should be small like 1.75 (not multiplied)')
    print('  → But then payout calculation is wrong because it expects RUPEES')
    print('  → Policy lookup divides by 100,000 to get lakhs')
    print('  → If it gets 1.75 rupees, it becomes 0.0000175 lakhs → out of policy range → 0 payout')
elif original_self > 100000:
    print('DIAGNOSIS: Values are in RUPEES and WERE multiplied')
    print('  → Disb file was loaded as SUMMARY format')
    print('  → Values were converted to rupees correctly')
    print('  → But payout is still 0, so different problem')
else:
    print('DIAGNOSIS: Indeterminate scale')
    print(f'  → Original value: {original_self}')
