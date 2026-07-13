import pandas as pd

clawback_lo_names = [
    '3160_vinaydurganagarajsaibommidi',
    '3359_vindhchevulamaddi',
    '3615_arilkumarmodhugula',
    '4104_vempallinage',
    '4133_ashokopulla',
    '4219_nainasingrathore',
    '4255_ishwarsghbidawat',
    'heeraiamnayak',
    'hiteshbarmar'
]

ro_file = r"c:\Users\Mayank Jain\Desktop\sales-ro-payout\backend\input\RO -Mayank.xlsx"
ro_df = pd.read_excel(ro_file)

print("=" * 100)
print("🔍 TRYING TO MATCH MISSING EMPLOYEES")
print("=" * 100)

for lo_name in clawback_lo_names:
    # Extract the numeric code if present
    parts = lo_name.split('_')
    code_str = parts[0] if parts[0].isdigit() else None
    name_part = lo_name.replace(code_str + '_', '') if code_str else lo_name
    
    print(f"\n🔎 Looking for: {lo_name}")
    if code_str:
        print(f"   Code: {code_str}, Name: {name_part}")
        # Try to find by code first
        by_code = ro_df[ro_df['Code'] == int(code_str)]
        if len(by_code) > 0:
            print(f"   ✅ Found by code: {by_code.iloc[0]['Name']}")
            continue
    
    # Try partial match on LO User name
    for idx, row in ro_df.iterrows():
        lo_user = str(row['LO User name']).lower()
        if name_part.lower() in lo_user or lo_user in name_part.lower():
            print(f"   ✅ Partial match: Code {row['Code']}: {row['Name']} (LO: {row['LO User name']})")

# Also check if these codes exist in RO at all
print("\n" + "=" * 100)
print("📋 CHECKING IF CODES EXIST IN RO MASTER")
print("=" * 100)

codes_to_check = [3160, 3359, 3615, 4104, 4133, 4219, 4255, 930, 1622]  # Extracted codes + some from reference

for code in codes_to_check:
    emp = ro_df[ro_df['Code'] == code]
    if len(emp) > 0:
        print(f"✅ Code {code}: {emp.iloc[0]['Name']:30s} | LO: {emp.iloc[0]['LO User name']}")
    else:
        print(f"❌ Code {code}: NOT FOUND IN RO")
