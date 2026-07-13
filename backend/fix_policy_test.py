import openpyxl
import os

os.makedirs('test_input', exist_ok=True)

# ============================================================================
# Correct Policy File Format
# ============================================================================
wb_policy = openpyxl.Workbook()
ws_policy = wb_policy.active
ws_policy.title = "RO"

# Add some header rows (rows 1-11) to match expected format
for i in range(1, 12):
    ws_policy[f'A{i}'] = f"Header {i}"

# Row 12: Column headers
ws_policy['A12'] = "Slab"
ws_policy['B12'] = "< 3 MOB"
ws_policy['C12'] = "> 3 MOB"

# Row 13 onwards: Policy slabs with format "From - To"
slabs = [
    ("0 - 10", 0.0010, 0.0020),
    ("10 - 25", 0.0015, 0.0030),
    ("25 - 50", 0.0020, 0.0040),
    ("50 - 100", 0.0030, 0.0060),
    ("100+", 0.0050, 0.0080),
]

for idx, (slab, rate_lt3, rate_gt3) in enumerate(slabs, 13):
    ws_policy[f'A{idx}'] = slab
    ws_policy[f'B{idx}'] = rate_lt3
    ws_policy[f'C{idx}'] = rate_gt3

wb_policy.save('test_input/Policy_test.xlsx')
print('✓ Policy file created with correct format')
