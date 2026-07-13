import openpyxl
from openpyxl.worksheet.worksheet import Worksheet
import os

# Create output directory
os.makedirs('test_input', exist_ok=True)

print('Creating test files...')

# ============================================================================
# Test 1: RO Master File (Summary format detection test)
# ============================================================================
wb_ro = openpyxl.Workbook()
ws_ro = wb_ro.active
ws_ro.title = "EMP"

# Headers
ws_ro['A1'] = "Code"
ws_ro['B1'] = "Name"
ws_ro['C1'] = "DOJ"
ws_ro['D1'] = "Status"
ws_ro['E1'] = "DOL"
ws_ro['F1'] = "LO User name"
ws_ro['G1'] = "Branch"
ws_ro['H1'] = "Region"

# Sample data  
ws_ro['A2'] = 48
ws_ro['B2'] = "Rajesh Ramesh Kangane"
ws_ro['C2'] = "2012-06-01"
ws_ro['D2'] = "Active"
ws_ro['E2'] = None
ws_ro['F2'] = "rajeshk"
ws_ro['G2'] = "Nashik 1"
ws_ro['H2'] = "MH - Mumbai"

# Add more employees
data = [
    (222, "Nirmal Shaktawat", "2016-06-07", "Active", None, "nirmals", "Udaipur", "West Rajasthan"),
    (471, "Sonu Singh", "2019-09-16", "Active", None, "sonusingh", "Alwar", "East Rajasthan"),
]

for idx, (code, name, doj, status, dol, louser, branch, region) in enumerate(data, 3):
    ws_ro[f'A{idx}'] = code
    ws_ro[f'B{idx}'] = name
    ws_ro[f'C{idx}'] = doj
    ws_ro[f'D{idx}'] = status
    ws_ro[f'E{idx}'] = dol
    ws_ro[f'F{idx}'] = louser
    ws_ro[f'G{idx}'] = branch
    ws_ro[f'H{idx}'] = region

wb_ro.save('test_input/RO_test.xlsx')
print('✓ RO Master file created')

# ============================================================================
# Test 2: Disbursement File (Summary format with Code + Disb columns)
# ============================================================================
wb_disb = openpyxl.Workbook()
ws_disb = wb_disb.active
ws_disb.title = "Sheet1"

# Headers
ws_disb['A1'] = "Code"
ws_disb['B1'] = "Name"
ws_disb['C1'] = "Status"
ws_disb['D1'] = "DOJ"
ws_disb['E1'] = "DOL"
ws_disb['F1'] = "LO User name"
ws_disb['G1'] = "Branch"
ws_disb['H1'] = "Region"
ws_disb['I1'] = "Disbursement Self"
ws_disb['J1'] = "Disbursement amount (Connector )"
ws_disb['K1'] = "May FD Count"
ws_disb['L1'] = "1st Time Bounce"

# Data (values in LAKHS - this is critical!)
ws_disb['A2'] = 48
ws_disb['B2'] = "Rajesh Ramesh Kangane"
ws_disb['C2'] = "Active"
ws_disb['D2'] = "2012-06-01"
ws_disb['E2'] = None
ws_disb['F2'] = "rajeshk"
ws_disb['G2'] = "Nashik 1"
ws_disb['H2'] = "MH - Mumbai"
ws_disb['I2'] = 1.75  # in LAKHS
ws_disb['J2'] = 0.12  # in LAKHS
ws_disb['K2'] = 2     # FD count
ws_disb['L2'] = "No"

ws_disb['A3'] = 222
ws_disb['B3'] = "Nirmal Shaktawat"
ws_disb['C3'] = "Active"
ws_disb['D3'] = "2016-06-07"
ws_disb['E3'] = None
ws_disb['F3'] = "nirmals"
ws_disb['G3'] = "Udaipur"
ws_disb['H3'] = "West Rajasthan"
ws_disb['I3'] = 0.00002  # tiny value in LAKHS
ws_disb['J3'] = 0.00011  # tiny value
ws_disb['K3'] = 1
ws_disb['L3'] = "No"

ws_disb['A4'] = 471
ws_disb['B4'] = "Sonu Singh"
ws_disb['C4'] = "Active"
ws_disb['D4'] = "2019-09-16"
ws_disb['E4'] = None
ws_disb['F4'] = "sonusingh"
ws_disb['G4'] = "Alwar"
ws_disb['H4'] = "East Rajasthan"
ws_disb['I4'] = 0.00002  # tiny value
ws_disb['J4'] = 0.000062  # tiny value
ws_disb['K4'] = 2
ws_disb['L4'] = "No"

wb_disb.save('test_input/Disb_test.xlsx')
print('✓ Disbursement file created')

# ============================================================================
# Test 3: Policy File
# ============================================================================
wb_policy = openpyxl.Workbook()
ws_policy = wb_policy.active
ws_policy.title = "RO"

# Headers
ws_policy['A1'] = "1. Relationship Officers"
ws_policy['B1'] = "From"
ws_policy['C1'] = "To"
ws_policy['D1'] = "<3 MOB"
ws_policy['E1'] = ">3 MOB"

# Sample policy rates
ws_policy['A2'] = "Slab 1"
ws_policy['B2'] = 0
ws_policy['C2'] = 10
ws_policy['D2'] = 0.0010
ws_policy['E2'] = 0.0020

ws_policy['A3'] = "Slab 2"
ws_policy['B3'] = 10
ws_policy['C3'] = 25
ws_policy['D3'] = 0.0015
ws_policy['E3'] = 0.0030

ws_policy['A4'] = "Slab 3"
ws_policy['B4'] = 25
ws_policy['C4'] = 50
ws_policy['D4'] = 0.0020
ws_policy['E4'] = 0.0040

ws_policy['A5'] = "Slab 4"
ws_policy['B5'] = 50
ws_policy['C5'] = 100
ws_policy['D5'] = 0.0030
ws_policy['E5'] = 0.0060

ws_policy['A6'] = "Slab 5"
ws_policy['B6'] = 100
ws_policy['C6'] = 999999
ws_policy['D6'] = 0.0050
ws_policy['E6'] = 0.0080

wb_policy.save('test_input/Policy_test.xlsx')
print('✓ Policy file created')

print()
print('Test files created in test_input/')
print('Now testing the pipeline...')
