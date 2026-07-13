import openpyxl
import os

os.makedirs('test_input', exist_ok=True)

# ============================================================================
# RO Master File
# ============================================================================
wb_ro = openpyxl.Workbook()
ws_ro = wb_ro.active
ws_ro.title = "EMP"

# Headers
headers_ro = ["Code", "Name", "DOJ", "Status", "DOL", "LO User name", "Branch", "Region"]
for col_idx, header in enumerate(headers_ro, 1):
    ws_ro.cell(row=1, column=col_idx, value=header)

# Data - employees with diverse tenure
data_ro = [
    (48, "Rajesh Ramesh Kangane", "2012-06-01", "Active", None, "rajeshk", "Nashik 1", "MH - Mumbai"),
    (222, "Nirmal Shaktawat", "2016-06-07", "Active", None, "nirmals", "Udaipur", "West Rajasthan"),
    (471, "Sonu Singh", "2019-09-16", "Active", None, "sonusingh", "Alwar", "East Rajasthan"),
    (614, "Premchand Jangid", "2021-06-22", "Active", None, "premchand", "Kishangarh", "East Rajasthan"),
]

for row_idx, (code, name, doj, status, dol, louser, branch, region) in enumerate(data_ro, 2):
    ws_ro.cell(row=row_idx, column=1, value=code)
    ws_ro.cell(row=row_idx, column=2, value=name)
    ws_ro.cell(row=row_idx, column=3, value=doj)
    ws_ro.cell(row=row_idx, column=4, value=status)
    ws_ro.cell(row=row_idx, column=5, value=dol)
    ws_ro.cell(row=row_idx, column=6, value=louser)
    ws_ro.cell(row=row_idx, column=7, value=branch)
    ws_ro.cell(row=row_idx, column=8, value=region)

wb_ro.save('test_input/RO_test.xlsx')
print('✓ RO Master file created')

# ============================================================================
# Disbursement File - Summary Format (Code + Disb columns)
# ALL VALUES IN LAKHS!
# ============================================================================
wb_disb = openpyxl.Workbook()
ws_disb = wb_disb.active
ws_disb.title = "Sheet1"

# Headers
headers_disb = ["Code", "Name", "Status", "DOJ", "DOL", "LO User name", "Branch", "Region", 
                "Disbursement Self", "Disbursement amount (Connector )", "May FD Count", "1st Time Bounce"]
for col_idx, header in enumerate(headers_disb, 1):
    ws_disb.cell(row=1, column=col_idx, value=header)

# Data - realistic values IN LAKHS
data_disb = [
    (48, "Rajesh Ramesh Kangane", "Active", "2012-06-01", None, "rajeshk", "Nashik 1", "MH - Mumbai", 
     1.75, 0.12, 2, "No"),  # 1.75 lakhs self, 0.12 lakhs connector = 1.87 total
    (222, "Nirmal Shaktawat", "Active", "2016-06-07", None, "nirmals", "Udaipur", "West Rajasthan", 
     0.50, 0.08, 1, "No"),  # 0.50 lakhs self, 0.08 lakhs connector
    (471, "Sonu Singh", "Active", "2019-09-16", None, "sonusingh", "Alwar", "East Rajasthan", 
     0.75, 0.05, 2, "No"),  # 0.75 lakhs self, 0.05 lakhs connector
    (614, "Premchand Jangid", "Active", "2021-06-22", None, "premchand", "Kishangarh", "East Rajasthan", 
     2.50, 0.20, 6, "No"),  # 2.50 lakhs self, 0.20 lakhs connector = 2.70 total
]

for row_idx, (code, name, status, doj, dol, louser, branch, region, self_val, conn_val, fd, bounce) in enumerate(data_disb, 2):
    ws_disb.cell(row=row_idx, column=1, value=code)
    ws_disb.cell(row=row_idx, column=2, value=name)
    ws_disb.cell(row=row_idx, column=3, value=status)
    ws_disb.cell(row=row_idx, column=4, value=doj)
    ws_disb.cell(row=row_idx, column=5, value=dol)
    ws_disb.cell(row=row_idx, column=6, value=louser)
    ws_disb.cell(row=row_idx, column=7, value=branch)
    ws_disb.cell(row=row_idx, column=8, value=region)
    ws_disb.cell(row=row_idx, column=9, value=self_val)  # IN LAKHS
    ws_disb.cell(row=row_idx, column=10, value=conn_val)  # IN LAKHS
    ws_disb.cell(row=row_idx, column=11, value=fd)
    ws_disb.cell(row=row_idx, column=12, value=bounce)

wb_disb.save('test_input/Disb_test.xlsx')
print('✓ Disbursement file created')

# ============================================================================
# Policy File
# ============================================================================
wb_policy = openpyxl.Workbook()
ws_policy = wb_policy.active
ws_policy.title = "RO"

# Add header rows (rows 1-11)
for i in range(1, 12):
    ws_policy[f'A{i}'] = f"Header {i}"

# Row 12: Column headers
ws_policy['A12'] = "Slab"
ws_policy['B12'] = "< 3 MOB"
ws_policy['C12'] = "> 3 MOB"

# Row 13 onwards: Policy slabs (From - To format)
# Values are rates (e.g., 0.0010 = 0.10%)
slabs = [
    ("0 - 1", 0.0010, 0.0020),
    ("1 - 5", 0.0015, 0.0030),
    ("5 - 10", 0.0020, 0.0040),
    ("10 - 50", 0.0030, 0.0060),
    ("50+", 0.0050, 0.0080),
]

for idx, (slab, rate_lt3, rate_gt3) in enumerate(slabs, 13):
    ws_policy[f'A{idx}'] = slab
    ws_policy[f'B{idx}'] = rate_lt3
    ws_policy[f'C{idx}'] = rate_gt3

wb_policy.save('test_input/Policy_test.xlsx')
print('✓ Policy file created')

print()
print('Test files created with REALISTIC values:')
print('  - RO Master: 4 employees')
print('  - Disbursement: 4 employees with values in LAKHS')
print('  - Policy: 5 rate slabs')
