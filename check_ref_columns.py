import pandas as pd

ref_file = r"c:\Users\Mayank Jain\Downloads\RO Inct - May'26.xlsx"
ref_df = pd.read_excel(ref_file)

print("=" * 80)
print("🔍 REFERENCE FILE COLUMN DETAILS")
print("=" * 80)

print(f"\nAll columns:\n{ref_df.columns.tolist()}")

# Focus on Sakthivelavan
sak = ref_df[ref_df['Code'] == 1741]

print(f"\n" + "=" * 80)
print("SAKTHIVELAVAN (Code 1741)")
print("=" * 80)

# Show all columns for this employee
for col in ref_df.columns:
    if col not in ['Consider for Last Month End date']:  # Skip date column for clarity
        val = sak[col].values[0]
        print(f"{col:50s}: {val}")

# Check calculation for Total Incentive
print(f"\n" + "=" * 80)
print("CHECKING TOTAL INCENTIVE CALCULATION")
print("=" * 80)

disb_self = sak['Disbursement Self'].values[0]
disb_connector = sak['Disbursement amount (Connector )'].values[0]
connector_60 = sak['Connector of the Total 60%'].values[0]
incentive_disb = sak['Incentive Disbursement'].values[0]
disb_incentive = sak['Disb Incentive'].values[0]
fd_inc = sak['FD Incentive'].values[0]
add_fd = sak['Additional FD Incentive Q1'].values[0]
total_inc = sak['Total Incentive'].values[0]

print(f"Disbursement Self: {disb_self}")
print(f"Disbursement Connector: {disb_connector}")
print(f"Connector 60%: {connector_60}")
print(f"Incentive Disbursement: {incentive_disb}")
print(f"Disb Incentive: {disb_incentive}")
print(f"FD Incentive: {fd_inc}")
print(f"Additional FD Incentive Q1: {add_fd}")
print(f"Total Incentive: {total_inc}")

print(f"\nTesting formula:")
print(f"  Incentive Disbursement + Disb Incentive: {incentive_disb} + {disb_incentive} = {incentive_disb + disb_incentive}")
print(f"  + FD Incentive: {fd_inc}")
print(f"  + Additional FD: {add_fd}")
print(f"  = {incentive_disb + disb_incentive + fd_inc + add_fd}")
print(f"  vs Total Incentive: {total_inc}")

# Try another combination
print(f"\nAlternative formula:")
print(f"  (Self + Connector) * Rate = Total Incentive?")
# Need to figure out the rate from the data

# Check a few more employees
print(f"\n" + "=" * 80)
print("CHECKING OTHER EMPLOYEES")
print("=" * 80)

sample = ref_df.head(20)
for idx, row in sample.iterrows():
    if row['Total Incentive'] > 0:
        print(f"\n{row['Name'][:30]:30s}:")
        print(f"  Incentive Disb: {row['Incentive Disbursement']:>10.0f} + Disb Inc: {row['Disb Incentive']:>10.0f} = {row['Incentive Disbursement'] + row['Disb Incentive']:>10.0f}")
        print(f"  + FD Inc: {row['FD Incentive']:>10.0f} = {row['Incentive Disbursement'] + row['Disb Incentive'] + row['FD Incentive']:>10.0f}")
        print(f"  Total Inc: {row['Total Incentive']:>10.0f}")
