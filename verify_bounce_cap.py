import openpyxl
import pandas as pd

# Load the workbook
wb = openpyxl.load_workbook('backend/output/Payout_Report.xlsx')
ws = wb.active

print("="*100)
print("VERIFICATION: 1st Time Bounce & 80000 Cap")
print("="*100)

# Check header row
print("\nColumn Headers:")
print("-" * 100)

headers = {}
for col_num, cell in enumerate(ws[1], 1):
    if cell.value:
        headers[col_num] = cell.value
        print(f"Col {col_num:2d}: {str(cell.value)}")

# Find key columns
bounce_col = None
grand_total_col = None
clawback_col = None

for col_num, header in headers.items():
    if "1st Time Bounce" in str(header):
        bounce_col = col_num
    if "Grand Incentive Total" in str(header):
        grand_total_col = col_num
    if "Clawback 20%" in str(header):
        clawback_col = col_num

print("\n" + "="*100)
print("SAMPLE VERIFICATION (Checking 28 Clawback Employees & 80000 Cap)")
print("="*100)

# Sample data
employee_codes = [930, 1039, 1622, 1741, 2037, 2588, 2725, 2812, 2896, 3160]

for row_num in range(2, min(50, ws.max_row + 1)):
    code_cell = ws.cell(row_num, 1)  # Code is first column
    if code_cell.value and int(code_cell.value) in employee_codes:
        name_cell = ws.cell(row_num, 2)
        bounce_cell = ws.cell(row_num, bounce_col) if bounce_col else None
        clawback_cell = ws.cell(row_num, clawback_col) if clawback_col else None
        grand_total_cell = ws.cell(row_num, grand_total_col) if grand_total_col else None
        
        print(f"\n✓ Code {code_cell.value}: {name_cell.value}")
        print(f"  1st Time Bounce: {bounce_cell.value if bounce_cell else 'N/A'}")
        print(f"  Clawback 20%: {clawback_cell.value if clawback_cell else 'N/A'}")
        print(f"  Grand Incentive Total: {grand_total_cell.value if grand_total_cell else 'N/A'} (Should be capped at 80000)")

# Check for values > 80000 (should be capped)
print("\n" + "="*100)
print("CHECKING FOR VALUES > 80000 (Should All Be Capped At 80000)")
print("="*100)

if grand_total_col:
    over_cap = []
    for row_num in range(2, ws.max_row + 1):
        cell_value = ws.cell(row_num, grand_total_col).value
        if cell_value and isinstance(cell_value, (int, float)) and cell_value > 80000:
            over_cap.append((row_num, cell_value))
    
    if over_cap:
        print(f"\n⚠️ Found {len(over_cap)} values over 80000:")
        for row_num, value in over_cap[:5]:
            code = ws.cell(row_num, 1).value
            name = ws.cell(row_num, 2).value
            print(f"  Row {row_num}: Code {code} ({name}): {value}")
    else:
        print("\n✅ All values are properly capped at or below 80000!")

print("\n" + "="*100)
print("✅ VERIFICATION COMPLETE")
print("="*100)
