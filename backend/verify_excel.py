from openpyxl import load_workbook

wb = load_workbook('output/Payout_Report.xlsx')
ws = wb.active

print('SAMPLE DATA FROM EXCEL:')
print('='*80)
print('Row | LO Code | LO Name           | Total HL Disb | Payout (₹)  | Format')
print('-'*80)

for i in range(2, 10):
    code = ws[f'A{i}'].value
    name = str(ws[f'B{i}'].value)[:17] if ws[f'B{i}'].value else ''
    disb = ws[f'F{i}'].value
    payout = ws[f'G{i}'].value
    fmt = ws[f'G{i}'].number_format
    print(f'{i:3} | {code:7} | {name:17} | {disb:13} | {payout:11} | {fmt}')

print()
print('Looking for rows with PAYOUTS (non-zero):')
print('-'*80)
found_count = 0
for i in range(2, ws.max_row + 1):
    payout = ws[f'G{i}'].value
    if payout and payout > 0:
        found_count += 1
        if found_count <= 5:
            code = ws[f'A{i}'].value
            name = str(ws[f'B{i}'].value)[:20]
            print(f'Row {i}: Code {code} | {name:20} | Payout: ₹{payout:,}')

print(f'\nTotal rows with payouts > 0: {found_count}')
