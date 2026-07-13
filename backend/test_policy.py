import pandas as pd
from services.policy_reader import load_policy, get_policy_rate

# Load policy
policy_df = load_policy('input/Policy - Sales RO.xlsx')

print('POLICY DATA LOADED')
print('='*70)
print(policy_df)
print()

print('TESTING POLICY RATES')
print('='*70)

# Test for amount 19.99949, MOB category >3 MOB
amount = 19.99949
mob_category = '>3 MOB'

print(f'Amount: {amount:.5f} Lakh')
print(f'MOB Category: {mob_category}')
print()

# Find applicable slab
applicable = policy_df[(policy_df["From"] <= amount) & (policy_df["To"] >= amount)]
print(f'Applicable slab rows:')
print(applicable)
print()

if not applicable.empty:
    rate = get_policy_rate(amount, mob_category, policy_df)
    print(f'Rate from get_policy_rate(): {rate}')
    payout = amount * rate
    print(f'Payout: {amount:.5f} * {rate} = {payout:.5f} Lakh = ₹{int(payout * 100000):,}')
else:
    print('ERROR: No applicable slab found!')
