import pandas as pd


class ValidationError(Exception):
    """Custom exception for validation errors"""
    pass


def validate_ro_file(df):
    """
    Validate RO Master file has required columns (expects standardized column names from find_ro_sheet)
    
    Args:
        df: DataFrame from RO file (with standardized column names)
    
    Raises:
        ValidationError: If required columns are missing
    """
    required_columns = {"Code", "DOJ"}
    df_columns = set(df.columns)
    
    missing_columns = required_columns - df_columns
    if missing_columns:
        raise ValidationError(f"RO file missing columns: {', '.join(missing_columns)}")
    
    # Check if Name or LO User name column exists
    if "Name" not in df_columns and "LO User name" not in df_columns:
        raise ValidationError("RO file missing employee name column (Name or LO User name)")
    
    return True


def find_ro_sheet(file_path):
    """
    Dynamically find the correct sheet in RO file with required columns
    Performs case-insensitive column matching to handle different naming conventions
    
    Args:
        file_path: Path to RO Master Excel file
    
    Returns:
        Tuple of (sheet_name, DataFrame with standardized column names)
    
    Raises:
        ValidationError: If no sheet has required columns
    """
    try:
        xls = pd.ExcelFile(file_path)
        code_aliases = {"code", "employee code", "emp code"}
        doj_aliases = {"doj", "date of joining"}
        
        # Check all sheets for required columns (case-insensitive)
        for sheet_name in xls.sheet_names:
            try:
                df = pd.read_excel(file_path, sheet_name=sheet_name)
                df.columns = df.columns.str.strip()
                
                # Create lowercase version of column names for comparison
                df_columns_lower = {col.lower(): col for col in df.columns if isinstance(col, str) and pd.notna(col)}
                df_columns_set = set(df_columns_lower.keys())
                
                # Check if sheet has required columns (case-insensitive)
                code_column = next((df_columns_lower[name] for name in code_aliases if name in df_columns_set), None)
                doj_column = next((df_columns_lower[name] for name in doj_aliases if name in df_columns_set), None)
                if code_column and doj_column:
                    # Also check for name or lo user name (case-insensitive)
                    has_name = any(col.lower() in ["name", "lo user name"] for col in df_columns_lower.keys())
                    
                    if has_name:
                        # Standardize column names to expected format
                        rename_map = {}
                        for lower_col, actual_col in df_columns_lower.items():
                            if actual_col == code_column:
                                rename_map[actual_col] = "Code"
                            elif actual_col == doj_column:
                                rename_map[actual_col] = "DOJ"
                            elif lower_col == "name":
                                rename_map[actual_col] = "Name"
                            elif lower_col == "lo user name":
                                rename_map[actual_col] = "LO User name"
                        
                        df = df.rename(columns=rename_map)
                        return sheet_name, df
            except Exception as e:
                continue
        
        # If no sheet found with required columns, provide helpful error
        available_sheets = []
        for sheet_name in xls.sheet_names:
            try:
                df = pd.read_excel(file_path, sheet_name=sheet_name)
                df.columns = df.columns.str.strip()
                cols = [str(c) for c in df.columns if isinstance(c, str) and pd.notna(c)]
                available_sheets.append(f"  Sheet '{sheet_name}': {', '.join(cols)}")
            except Exception:
                available_sheets.append(f"  Sheet '{sheet_name}': [Error reading sheet]")
        
        error_msg = f"No sheet found with required columns (Code/CODE, DOJ/Doj, Name/NAME/LO User name).\n\nAvailable sheets and columns:\n" + "\n".join(available_sheets)
        raise ValidationError(error_msg)
    
    except ValidationError:
        raise
    except Exception as e:
        raise ValidationError(f"Error scanning RO file sheets: {e}")


def validate_policy_file(df):
    """
    Validate Policy file has required data
    
    Args:
        df: DataFrame from Policy file (already processed)
    
    Raises:
        ValidationError: If required data is missing
    """
    if df.empty:
        raise ValidationError("Policy file is empty or invalid")
    
    return True


def validate_disbursement_file(file_path):
    """
    Validate Disbursement file and find the correct sheet with required columns.
    Supports two formats dynamically:
      - Format A (raw dashboard): has LO + ZONE + Total Disb
      - Format B (summary/incentive): has Code/Employee Code + Disbursement Self or Total Disb

    Returns:
        (sheet_name, format_type): format_type is 'standard' or 'summary'
    """
    try:
        xls = pd.ExcelFile(file_path)

        # Columns that indicate a standard disbursement dashboard (Format A)
        standard_required = {"lo", "zone"}
        disb_col_variants = {"total disb lka", "total disb"}

        # Columns that indicate a summary/incentive sheet (Format B)
        summary_code_variants = {"code", "employee code", "emp code"}
        summary_disb_variants = {
            "disbursement self", "total disb", "total disb lka",
            "disbursement amount (connector )", "disbursement amount (connector)"
        }

        for sheet_name in xls.sheet_names:
            try:
                df = pd.read_excel(file_path, sheet_name=sheet_name, nrows=5)
                df.columns = [str(col).strip() for col in df.columns]
                cols_lower = {col.lower() for col in df.columns}

                # ─────────────────────────────────────────────────────────────────────
                # IMPORTANT: Check Format B (Summary) FIRST because it's more specific
                # If file has both LO+ZONE and Code+Disbursement, prioritize Summary
                # ─────────────────────────────────────────────────────────────────────
                
                # Check Format B: Code + any disbursement column (SUMMARY FORMAT)
                has_code = any(v in cols_lower for v in summary_code_variants)
                has_disb = any(v in cols_lower for v in summary_disb_variants)
                if has_code and has_disb:
                    return sheet_name, "summary"

                # Check Format A: LO + ZONE + Total Disb (STANDARD FORMAT)
                if standard_required.issubset(cols_lower):
                    if any(v in cols_lower for v in disb_col_variants):
                        return sheet_name, "standard"

            except Exception:
                continue

        # No matching sheet found — give a detailed error
        available_sheets = []
        for sheet_name in xls.sheet_names:
            try:
                df = pd.read_excel(file_path, sheet_name=sheet_name, nrows=3)
                df.columns = [str(col).strip() for col in df.columns]
                cols = [c for c in df.columns if c and c.lower() != "nan"]
                available_sheets.append(f"Sheet '{sheet_name}': {', '.join(cols)}")
            except Exception:
                available_sheets.append(f"Sheet '{sheet_name}': [Error reading sheet]")

        error_msg = (
            "No sheet found with required columns (LO, ZONE, Total Disb/Total Disb lka) "
            "or summary format (Code + Disbursement Self / Total Disb).\n\n"
            "Available sheets and columns:\n" + "\n".join(available_sheets)
        )
        raise ValidationError(error_msg)

    except ValidationError:
        raise
    except Exception as e:
        raise ValidationError(f"Error validating disbursement file: {e}")
