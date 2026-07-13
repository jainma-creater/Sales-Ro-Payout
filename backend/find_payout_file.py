#!/usr/bin/env python
import os
import pandas as pd

# Try to find the Payout_Report file
search_paths = [
    r'C:\Users\Mayank Jain\Downloads',
    r'C:\Users\Mayank Jain\Desktop',
    r'C:\Users\Mayank Jain\Desktop\sales-ro-payout',
    r'.'
]

found = False
for search_path in search_paths:
    try:
        for file in os.listdir(search_path):
            if 'Payout_Report' in file and file.endswith('.xlsx'):
                full_path = os.path.join(search_path, file)
                print(f'Found: {full_path}')
                
                df = pd.read_excel(full_path)
                print(f'\nColumns ({len(df.columns)}):')
                for i, col in enumerate(df.columns, 1):
                    print(f'  {i}. {col}')
                
                print(f'\nFirst row data:')
                if len(df) > 0:
                    row = df.iloc[0]
                    for col in df.columns:
                        val = row[col]
                        print(f'  {col}: {val}')
                
                found = True
                break
    except:
        pass
    
    if found:
        break

if not found:
    print('File not found in:')
    for p in search_paths:
        print(f'  {p}')
