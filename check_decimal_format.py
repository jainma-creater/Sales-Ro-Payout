import openpyxl
from openpyxl.utils import get_column_letter

# Load the workbook
wb = openpyxl.load_workbook('backend/output/Payout_Report.xlsx')
ws = wb.active

print("="*80)
print("DECIMAL FORMAT VERIFICATION")
print("="*80)

# Check header row
print("\nColumn Headers and Formats:")
print("-" * 80)

for col_num, cell in enumerate(ws[1], 1):
    col_header = cell.value
    if col_header:
        print(f"Col {col_num:2d}: {str(col_header):40s}")

# Sample monetary columns and their values
print("\n" + "="*80)
print("SAMPLE DATA WITH FORMATTING")
print("="*80)

# Get column numbers for key monetary columns
header_row = ws[1]
col_map = {}
for col_num, cell in enumerate(header_row, 1):
    if cell.value:
        col_map[cell.value] = col_num

# Check sample rows (rows 2-5)
monetary_cols = ['Disb Incentive', 'FD Incentive', 'Total Incentive', 'Clawback 20%', 'Grand Incentive Total -Capped Rs-80000/-']

for row_num in range(2, 6):  # Check first 3 data rows
    code_cell = ws.cell(row_num, col_map.get('Code', 1))
    name_cell = ws.cell(row_num, col_map.get('Name', 2))
    
    print(f"\nRow {row_num}: Code {code_cell.value} - {name_cell.value}")
    
    for col_name in monetary_cols:
        if col_name in col_map:
            col_num = col_map[col_name]
            cell = ws.cell(row_num, col_num)
            
            # Get the value and number format
            value = cell.value
            num_format = cell.number_format
            
            print(f"  {col_name:50s} = {value:>12} (Format: {num_format})")

print("\n" + "="*80)
print("✅ VERIFICATION COMPLETE")
print("="*80)
