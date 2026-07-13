from openpyxl import load_workbook

wb = load_workbook('output/Payout_Report.xlsx')
ws = wb.active

print('Checking ALL cells in Payout column (Column G):')
print('='*70)
print('First 30 rows:')
print('Row | Payout Value      | Data Type | Formatted As')
print('-'*70)

for i in range(2, 32):
    cell = ws[f'G{i}']
    print(f'{i:3} | {str(cell.value):17} | {type(cell.value).__name__:9} | {cell.number_format}')

print('\n' + '='*70)
print('Checking for non-zero values:')
non_zero_count = 0
for i in range(2, ws.max_row + 1):
    cell = ws[f'G{i}']
    if cell.value and cell.value > 0:
        non_zero_count += 1
        if non_zero_count <= 10:
            print(f'Row {i}: {cell.value} (formatted as: {cell.number_format})')

print(f'\nTotal non-zero payouts: {non_zero_count}')
