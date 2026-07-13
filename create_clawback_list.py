import pandas as pd

ref_file = r"c:\Users\Mayank Jain\Downloads\RO Inct - May'26.xlsx"
ref_df = pd.read_excel(ref_file)

# Get employees who should have clawback (1st Time Bounce = Yes AND 2≤FD≤4)
clawback_employees = ref_df[(ref_df['1st Time Bounce'] == 'Yes') & 
                             (ref_df['Total FD'] >= 2) & 
                             (ref_df['Total FD'] <= 4) &
                             (ref_df['Clawback 20%'] > 0)]['Code'].tolist()

print(f"Employees who should have clawback: {len(clawback_employees)}")
print(f"\nEmployee codes: {clawback_employees}")

# Save to a file for reference
with open('backend/clawback_employee_codes.txt', 'w') as f:
    for code in clawback_employees:
        f.write(f"{code}\n")

print("\nSaved to backend/clawback_employee_codes.txt")
