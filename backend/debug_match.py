import pandas as pd
from services.ro_reader import load_ro
from services.disb_reader import load_disb

ro = load_ro('input/RO -Mayank.xlsx')
disb = load_disb('input/Disb Data - May\'26 System.xlsx')

# Extract names from disbursement LO
disb['Name_from_LO'] = disb['LO'].apply(lambda x: x.split('_', 1)[1] if '_' in str(x) else str(x))

print('Sample disbursement names:')
print(disb[['LO', 'Name_from_LO']].head(10))
print()

# Check if we can match any names
print('Checking name matches...')
matched = 0
for idx, row in disb.head(20).iterrows():
    disb_name = row['Name_from_LO'].lower()
    matches = ro[ro['Name'].str.lower().str.contains(disb_name, na=False, regex=False)]
    if len(matches) > 0:
        print(f'Match: {disb_name} -> Code {matches.iloc[0]["Code"]}')
        matched += 1
    else:
        # Try partial match
        name_parts = disb_name.split()
        for part in name_parts:
            if len(part) > 3:
                partial_matches = ro[ro['Name'].str.lower().str.contains(part, na=False, regex=False)]
                if len(partial_matches) > 0:
                    print(f'Partial match on "{part}": {disb_name} -> Found {len(partial_matches)} matches')
                    break

print(f'\nTotal matches in first 20: {matched}')
