import pandas as pd

# These are the 28 employees from the user's list
clawback_lo_names = [
    '3160_vinaydurganagarajsaibommidi',
    '3324_kiransonatakke',
    '3332_shubhammahankar',
    '3342_shubhamghevande',
    '3359_vindhchevulamaddi',
    '3615_arilkumarmodhugula',
    '3665_rajukommari',
    '3780_shubhampramodrao',
    '3896_karthikpogula',
    '4104_vempallinage',
    '4133_ashokopulla',
    '4219_nainasingrathore',
    '4255_ishwarsghbidawat',
    '4293_gowrisankarsunkari',
    '4300_jivannamdeorathod',
    '4302_sureshkumarsivakoti',
    '4395_santhoshkumarsr',
    '4483_mahendervanga',
    '4511_vinodkumarbhat',
    'abhishekkumar_2725',
    'birendrapatel',
    'chandrahp_2588',
    'chandum_2812',
    'heeraiamnayak',
    'hiteshbarmar',
    'horilalbareth',
    'mohammadazaruddin_2896',
    'sakthivelavanm'
]

# Normalize these names (lowercase, remove special chars)
clawback_lo_normalized = [name.lower().strip() for name in clawback_lo_names]

print("=" * 100)
print("🔴 CLAWBACK EMPLOYEE LIST FROM USER")
print("=" * 100)
print(f"\nTotal employees: {len(clawback_lo_names)}")
print(f"Total records: 31")
print("\nEmployees:")
for i, name in enumerate(clawback_lo_names, 1):
    print(f"  {i:2d}. {name}")

# Try to match with RO Master
ro_file = r"c:\Users\Mayank Jain\Desktop\sales-ro-payout\backend\input\RO -Mayank.xlsx"
ro_df = pd.read_excel(ro_file)

print("\n" + "=" * 100)
print("📊 MATCHING WITH RO MASTER")
print("=" * 100)

matched = 0
for lo_name in clawback_lo_normalized:
    # Try to find in LO User name column
    matches = ro_df[ro_df['LO User name'].astype(str).str.lower().str.contains(lo_name, na=False)]
    if len(matches) > 0:
        matched += len(matches)
        for idx, row in matches.iterrows():
            print(f"✅ {lo_name:40s} → Code {row['Code']:4.0f}: {row['Name']}")
    else:
        print(f"❌ {lo_name:40s} → NOT FOUND")

print(f"\n\nMatched {matched} employees to RO Master codes")

# Extract codes for clawback
print("\n" + "=" * 100)
print("💾 CLAWBACK EMPLOYEE CODES TO USE")
print("=" * 100)

clawback_codes = []
for lo_name in clawback_lo_normalized:
    matches = ro_df[ro_df['LO User name'].astype(str).str.lower().str.contains(lo_name, na=False)]
    if len(matches) > 0:
        for idx, row in matches.iterrows():
            clawback_codes.append(int(row['Code']))

print(f"\nCodes: {sorted(set(clawback_codes))}")
print(f"Total unique codes: {len(set(clawback_codes))}")
print(f"\nPython list:")
print(f"clawback_employee_codes = {sorted(set(clawback_codes))}")
