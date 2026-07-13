import pandas as pd

ro_path = "RO -Mayank.xlsx"
ro_df = pd.read_excel(ro_path, sheet_name=0)
ro_df.columns = [str(col).strip() for col in ro_df.columns]

print("="*80)
print("RO MASTER LO USER NAME ANALYSIS")
print("="*80)

print(f"\nAll unique LO User names ({ro_df['LO User name'].nunique()} total):")
lo_names = sorted(ro_df['LO User name'].unique())

# Show first 30
for i, name in enumerate(lo_names[:30], 1):
    print(f"  {i:2d}. {name}")

# Check for numeric patterns
has_underscore = ro_df['LO User name'].astype(str).str.contains('_', na=False).sum()
print(f"\n\nLO User names with underscore: {has_underscore}")
print(f"LO User names without underscore: {len(ro_df) - has_underscore}")

if has_underscore > 0:
    print(f"\nSample with underscore:")
    samples_with = ro_df[ro_df['LO User name'].astype(str).str.contains('_', na=False)]['LO User name'].unique()[:5]
    for s in samples_with:
        print(f"  {s}")
