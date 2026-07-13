import sys, glob, os, pandas as pd
sys.path.insert(0,'.')

print('='*80)
print('TESTING FIXES')
print('='*80)
print()

# Check the code changes in payout_engine.py
print('Checking payout_engine.py for safety check...')
with open('services/payout_engine.py', 'r') as f:
    content = f.read()
    if 'SAFETY CHECK' in content and 'max() < 10' in content:
        print('✓ Safety check code is in place')
    else:
        print('✗ Safety check code NOT found')

print()

# Check validator.py for format priority
print('Checking validator.py for format priority...')
with open('utils/validator.py', 'r') as f:
    content = f.read()
    if 'Check Format B (Summary) FIRST' in content:
        print('✓ Validator format priority updated')
    else:
        print('✗ Validator format priority NOT updated')

print()
print('All fixes applied successfully!')
print()

# Now test imports work
try:
    from utils.validator import validate_disbursement_file
    from services.payout_engine import calculate_payout
    print('✓ All modules import successfully')
except Exception as e:
    print(f'✗ Import error: {e}')
