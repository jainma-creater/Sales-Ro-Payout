#!/usr/bin/env python
"""Test script to verify dynamic sheet detection"""

import sys
from pathlib import Path
import pandas as pd

# Add services to path
sys.path.insert(0, str(Path(__file__).parent))

from utils.validator import find_ro_sheet, validate_disbursement_file, ValidationError

def test_ro_file(file_path):
    """Test RO file sheet detection"""
    print(f"\n{'='*60}")
    print(f"Testing RO File: {file_path}")
    print(f"{'='*60}")
    
    try:
        xls = pd.ExcelFile(file_path)
        print(f"\nAvailable sheets: {xls.sheet_names}")
        
        for sheet_name in xls.sheet_names:
            df = pd.read_excel(file_path, sheet_name=sheet_name)
            df.columns = df.columns.str.strip()
            print(f"\n  Sheet '{sheet_name}':")
            print(f"    Columns: {list(df.columns)}")
            print(f"    Shape: {df.shape}")
            print(f"    Has 'Code': {'Code' in df.columns}")
            print(f"    Has 'DOJ': {'DOJ' in df.columns}")
            print(f"    Has 'Name': {'Name' in df.columns}")
            print(f"    Has 'LO User name': {'LO User name' in df.columns}")
        
        print(f"\nDynamic detection result:")
        sheet_name, df = find_ro_sheet(file_path)
        print(f"✓ Found correct sheet: '{sheet_name}'")
        print(f"  Columns: {list(df.columns)}")
        
    except ValidationError as e:
        print(f"✗ Validation Error:\n{e}")
    except Exception as e:
        print(f"✗ Error: {e}")


def test_disb_file(file_path):
    """Test Disbursement file sheet detection"""
    print(f"\n{'='*60}")
    print(f"Testing Disbursement File: {file_path}")
    print(f"{'='*60}")
    
    try:
        xls = pd.ExcelFile(file_path)
        print(f"\nAvailable sheets: {xls.sheet_names}")
        
        for sheet_name in xls.sheet_names:
            df = pd.read_excel(file_path, sheet_name=sheet_name)
            df.columns = df.columns.str.strip()
            print(f"\n  Sheet '{sheet_name}':")
            print(f"    Columns: {list(df.columns)}")
            print(f"    Shape: {df.shape}")
            print(f"    Has 'LO': {'LO' in df.columns}")
            print(f"    Has 'ZONE': {'ZONE' in df.columns}")
            has_disb = any(col.lower() == "total disb lka" for col in df.columns)
            print(f"    Has 'Total Disb lka': {has_disb}")
        
        print(f"\nDynamic detection result:")
        sheet_name = validate_disbursement_file(file_path)
        print(f"✓ Found correct sheet: '{sheet_name}'")
        
    except ValidationError as e:
        print(f"✗ Validation Error:\n{e}")
    except Exception as e:
        print(f"✗ Error: {e}")


if __name__ == "__main__":
    # Test with input files if they exist
    input_dir = Path("input")
    
    ro_files = list(input_dir.glob("*.xlsx")) + list(input_dir.glob("*.xls"))
    ro_files = [f for f in ro_files if "RO" in f.name or "ro" in f.name.lower()]
    
    if ro_files:
        test_ro_file(str(ro_files[0]))
    else:
        print("No RO files found in input directory")
    
    disb_files = list(input_dir.glob("*.xlsx")) + list(input_dir.glob("*.xls"))
    disb_files = [f for f in disb_files if "Disb" in f.name or "disb" in f.name.lower()]
    
    if disb_files:
        test_disb_file(str(disb_files[0]))
    else:
        print("No Disbursement files found in input directory")
