import pandas as pd
from utils.date_utils import calculate_mob, get_mob_category
from services.policy_reader import get_policy_rate


def calculate_payout(ro_df, disb_df, policy_df, reference_date, fd_df=None, bounce_df=None):
    """
    Main payout calculation logic
    
    Args:
        ro_df: RO Master DataFrame
        disb_df: Disbursement DataFrame
        policy_df: Policy DataFrame
        reference_date: Reference date string (DD-MMM-YYYY)
        fd_df: FD Data DataFrame (optional, will be loaded if not provided)
    
    Returns:
        DataFrame with complete payout calculation
    """
    try:
        disb_df_copy = disb_df.copy()
        ro_df_copy = ro_df.copy()
        
        # Extract Code from LO field in disbursement
        # Handle different formats: code_name, name_code, or name
        def extract_code_from_lo(lo_value):
            """Extract code from LO field handling multiple formats"""
            if pd.isna(lo_value):
                return None
            
            lo_str = str(lo_value).strip()
            
            # Format 1: code_name (e.g., "2924_prashanthgurindapalli")
            if "_" in lo_str:
                parts = lo_str.split("_")
                # Try first part
                try:
                    return int(parts[0])
                except:
                    # Try last part (name_code format)
                    try:
                        return int(parts[-1])
                    except:
                        pass
            
            # Format 2: pure code (e.g., "2924")
            try:
                return int(lo_str)
            except:
                pass
            
            return None
        
        disb_df_copy["LO_Code"] = disb_df_copy["LO_Normalized"].apply(extract_code_from_lo)
        
        # Ensure RO Code is also numeric for matching
        ro_df_copy["Code_numeric"] = pd.to_numeric(ro_df_copy["Code"], errors='coerce')
        
        # Determine PHP Name column (LO User name, PHP ID, or Name)
        php_name_col = None
        if "LO User name" in ro_df_copy.columns:
            php_name_col = "LO User name"
        elif "PHP ID" in ro_df_copy.columns:
            php_name_col = "PHP ID"
        else:
            php_name_col = "Name"

        # Normalize PHP Name for secondary name-based matching
        def normalize_name(val):
            if pd.isna(val):
                return None
            return str(val).lower().strip().replace("_", "").replace(" ", "")

        disb_cols = ["LO_Code", "LO_Normalized", "Total HL Disbursement", "Self_Sourced_Total", "Key_Partner_Total"]
        has_lo_name = "LO_Name" in disb_df_copy.columns
        if has_lo_name:
            disb_cols.append("LO_Name")
        if "FD_From_File" in disb_df_copy.columns:
            disb_cols.append("FD_From_File")
        if "Bounce_From_File" in disb_df_copy.columns:
            disb_cols.append("Bounce_From_File")

        # ── PASS 1: Merge by LO User name (primary reference) ──────────────
        # LO User name / PHP ID is the most reliable cross-file key
        # Normalize both sides: lowercase, strip spaces and underscores
        if has_lo_name:
            disb_by_name_full = (
                disb_df_copy[disb_df_copy["LO_Name"].notna()]
                .drop_duplicates(subset=["LO_Name"])
                .copy()
            )
            disb_by_name_full = disb_by_name_full.set_index("LO_Name")

            ro_name_norm = result_df[php_name_col].apply(normalize_name) if "result_df" in dir() else None

        # ── PASS 1: Merge by numeric Code ──────────────────────────────────
        result_df = pd.merge(
            ro_df_copy,
            disb_df_copy[disb_cols],
            left_on="Code_numeric",
            right_on="LO_Code",
            how="left"
        )

        # ── PASS 2: Fill unmatched rows by LO User name / PHP ID ───────────
        # For any employee where code-based merge gave no disbursement, 
        # try matching by normalized LO User name from the disbursement file.
        if has_lo_name:
            unmatched = result_df["Total HL Disbursement"].isna() | (result_df["Total HL Disbursement"] == 0)
            if unmatched.any():
                disb_by_name = (
                    disb_df_copy[disb_df_copy["LO_Name"].notna()]
                    .drop_duplicates(subset=["LO_Name"])
                    .set_index("LO_Name")
                )
                ro_name_norm = result_df[php_name_col].apply(normalize_name)
                fill_cols = ["Total HL Disbursement", "Self_Sourced_Total", "Key_Partner_Total"]
                if "FD_From_File" in disb_by_name.columns:
                    fill_cols.append("FD_From_File")
                if "Bounce_From_File" in disb_by_name.columns:
                    fill_cols.append("Bounce_From_File")
                for col in fill_cols:
                    if col in disb_by_name.columns:
                        filled = ro_name_norm.map(disb_by_name[col])
                        result_df.loc[unmatched, col] = result_df.loc[unmatched, col].fillna(filled[unmatched])
        
        # Get PHP Name from the determined column
        result_df["PHP Name"] = result_df[php_name_col]
        
        # Fill NaN disbursement with 0
        result_df["Total HL Disbursement"] = result_df["Total HL Disbursement"].fillna(0)
        result_df["Self_Sourced_Total"] = result_df["Self_Sourced_Total"].fillna(0)
        result_df["Key_Partner_Total"] = result_df["Key_Partner_Total"].fillna(0)
        
        # ─────────────────────────────────────────────────────────────────────────────
        # SAFETY CHECK: Robust scaling detection
        # If disbursement values are suspiciously small (< 500 rupees for anyone), multiply by 
        # 100,000 to convert from lakhs to rupees. This handles cases where the file was
        # incorrectly detected or values weren't multiplied by disb_reader.
        # ─────────────────────────────────────────────────────────────────────────────
        max_disb = result_df["Total HL Disbursement"].max()
        max_self = result_df["Self_Sourced_Total"].max()
        max_conn = result_df["Key_Partner_Total"].max()
        max_overall = max(max_disb, max_self, max_conn)
        
        # If max disbursement is tiny (< 500 rupees), it's definitely in wrong scale
        if max_overall > 0 and max_overall < 500:
            print(f"[SAFETY] Detected misscaled disbursement (max={max_overall}). Multiplying by 100,000...")
            result_df["Self_Sourced_Total"] *= 100_000
            result_df["Key_Partner_Total"] *= 100_000
            result_df["Total HL Disbursement"] *= 100_000
        
        # Use aggregated totals directly
        # Self = sum of all Self_Sourced for this employee
        result_df["Self"] = result_df["Self_Sourced_Total"]
        
        # Connector = sum of all Key_Partner for this employee
        result_df["Connector"] = result_df["Key_Partner_Total"]
        
        # Calculate ^.60% (60% of Connector)
        result_df["^.60%"] = result_df["Connector"] * 0.60
        
        # Calculate Overall Disb (Self + Connector)
        result_df["Overall Disb"] = result_df["Self"] + result_df["Connector"]
        
        # Calculate MOB for each employee (before formatting DOJ to string)
        result_df["MOB"] = result_df["DOJ"].apply(
            lambda x: calculate_mob(str(x), reference_date)
        )
        
        # Format DOJ column to DD-MMM-YY format
        result_df["DOJ"] = pd.to_datetime(result_df["DOJ"]).dt.strftime('%d-%b-%y')
        
        # Format DOL column to DD-MMM-YY format if it exists
        if "DOL" in result_df.columns:
            result_df["DOL"] = pd.to_datetime(result_df["DOL"]).dt.strftime('%d-%b-%y')
        
        # Determine MOB category
        result_df["MOB Category"] = result_df["MOB"].apply(get_mob_category)
        
        # NEW FORMULA: Total HL Disb (L) = Self + ^.60%
        # This is the value used for payout calculation
        # NOTE: Despite the (L) suffix, this is actually in RUPEES
        # The (L) is just part of the column name from the disbursement file
        result_df["Total HL Disb (L)"] = result_df["Self"] + result_df["^.60%"]
        
        # Calculate payout: 
        # Use Overall Disb to find the correct slab range (already in rupees)
        # Multiply by the policy rate to get final payout in rupees
        def calc_payout(row):
            total_hl = row["Total HL Disb (L)"]
            overall = row["Overall Disb"]
            mob = row["MOB Category"]
            rate = get_policy_rate(overall, mob, policy_df)
            payout = total_hl * rate
            return payout
        
        result_df["Payout"] = result_df.apply(calc_payout, axis=1)
        
        # ADD FD COLUMN: Count FD records for each employee from FD Data
        # FD column = count of how many times employee appears in FD Data sheet
        if fd_df is not None and not fd_df.empty:
            # Extract LO User name and Code from FD data's LO field
            # FD Data's LO format: 
            #   - "4787_gudapativenkateswararao" (code_name format)
            #   - "arunsahu" (direct name format)
            #   - "name_XXXX" (name_code format)
            #   - "XXXX" (pure code format)
            
            def extract_code_from_lo(lo_value):
                """Extract code from FD LO field"""
                if pd.isna(lo_value):
                    return None
                
                lo_str = str(lo_value).strip()
                
                # If it contains underscore, try to extract code
                if "_" in lo_str:
                    parts = lo_str.split("_")
                    # Try first part
                    try:
                        return int(parts[0])
                    except:
                        # Try last part
                        try:
                            return int(parts[-1])
                        except:
                            pass
                
                # Try to parse as pure number
                try:
                    return int(lo_str)
                except:
                    pass
                
                return None
            
            def extract_lo_name(lo_value):
                """Extract LO user name from FD LO field"""
                if pd.isna(lo_value):
                    return None
                
                lo_str = str(lo_value).strip()
                
                # If it contains underscore, take the name part (usually after underscore)
                if "_" in lo_str:
                    parts = lo_str.split("_")
                    # Find the non-numeric part
                    for part in parts:
                        if not part.isdigit():
                            return part.lower().strip()
                    return None
                
                # If purely numeric, no name
                if lo_str.isdigit():
                    return None
                
                return lo_str.lower().strip()
            
            fd_df_copy = fd_df.copy()
            fd_df_copy["FD_Code"] = fd_df_copy["LO"].apply(extract_code_from_lo)
            fd_df_copy["FD_Name"] = fd_df_copy["LO"].apply(extract_lo_name)
            
            # Create FD counts for matching by code
            fd_by_code = fd_df_copy[fd_df_copy["FD_Code"].notna()].groupby("FD_Code").size().reset_index(name="FD_By_Code")
            fd_by_code["FD_Code"] = fd_by_code["FD_Code"].astype(int)
            
            # Create FD counts for matching by name
            fd_by_name = fd_df_copy[fd_df_copy["FD_Name"].notna()].groupby("FD_Name").size().reset_index(name="FD_By_Name")
            
            # Merge FD counts by code (on Code field)
            result_df = pd.merge(
                result_df,
                fd_by_code,
                left_on="Code_numeric",
                right_on="FD_Code",
                how="left"
            )
            
            # Merge FD counts by name (on PHP Name field)
            result_df = pd.merge(
                result_df,
                fd_by_name,
                left_on=php_name_col,
                right_on="FD_Name",
                how="left"
            )
            
            # Combine both: take max of both matches (a record shouldn't be counted twice)
            result_df["FD"] = result_df[["FD_By_Code", "FD_By_Name"]].max(axis=1)
            result_df["FD"] = result_df["FD"].fillna(0).astype(int)
        else:
            # If no FD Data sheet, use FD_From_File from the disbursement summary if present
            if "FD_From_File" in result_df.columns:
                result_df["FD"] = result_df["FD_From_File"].fillna(0).astype(int)
            else:
                result_df["FD"] = 0
        
        # ADD FD Inc COLUMN: If FD > 3, then Rs.1500, else 0  (in RUPEES)
        result_df["FD Inc"] = result_df["FD"].apply(lambda x: 1500 if x > 3 else 0)
        
        # ADD Total Inc COLUMN: Payout + FD Inc
        result_df["Total Inc"] = result_df["Payout"] + result_df["FD Inc"]
        
        # ADD 1st Time Bounce — use file-driven input only
        result_df["1st Time Bounce"] = "No"

        if "Bounce_From_File" in result_df.columns:
            bounce_from_disb = (
                result_df["Bounce_From_File"]
                .fillna("No")
                .astype(str).str.strip()
                .map(lambda v: "Yes" if v.lower() == "yes" else "No")
            )
            result_df["1st Time Bounce"] = bounce_from_disb

        if bounce_df is not None and not bounce_df.empty:
            bounce_lookup = bounce_df.copy()
            print("Bounce merge Code_numeric dtype:", result_df["Code_numeric"].dtype)
            print("Bounce merge Bounce_Code dtype:", bounce_lookup["Bounce_Code"].dtype)
            print(
                "Bounce merge matching codes:",
                len(result_df[result_df["Code_numeric"].isin(bounce_lookup["Bounce_Code"])]),
            )
            if "Bounce_Code" in bounce_lookup.columns:
                bounce_by_code = bounce_lookup.dropna(subset=["Bounce_Code"]).drop_duplicates(
                    subset=["Bounce_Code"], keep="last"
                ).copy()
                bounce_by_code["Bounce_Code"] = pd.to_numeric(
                    bounce_by_code["Bounce_Code"], errors="coerce"
                )
                result_df = pd.merge(
                    result_df,
                    bounce_by_code[["Bounce_Code", "Bounce_From_File"]].rename(
                        columns={"Bounce_From_File": "Bounce_From_File_Bounce"}
                    ),
                    left_on="Code_numeric",
                    right_on="Bounce_Code",
                    how="left",
                )
                if "Bounce_From_File_Bounce" in result_df.columns:
                    result_df["1st Time Bounce"] = result_df["Bounce_From_File_Bounce"].fillna(result_df["1st Time Bounce"])
            if "Bounce_Name" in bounce_lookup.columns:
                bounce_by_name = bounce_lookup.dropna(subset=["Bounce_Name"]).drop_duplicates(subset=["Bounce_Name"], keep="last")
                if php_name_col in result_df.columns:
                    name_norm = result_df[php_name_col].apply(normalize_name)
                    name_map = bounce_by_name.set_index("Bounce_Name")["Bounce_From_File"]
                    matched_by_name = name_norm.map(name_map)
                    result_df["1st Time Bounce"] = matched_by_name.fillna(result_df["1st Time Bounce"])

        result_df["1st Time Bounce"] = (
            result_df["1st Time Bounce"]
            .fillna("No")
            .astype(str).str.strip()
            .map(lambda v: "Yes" if v.lower() == "yes" else "No")
        )

        print("=" * 60)
        print("Bounce Summary")
        print(result_df["1st Time Bounce"].value_counts())

        print("\nEmployees with Bounce")
        print(
    result_df[
        result_df["1st Time Bounce"] == "Yes"
    ][
        ["Code", "Name", "PHP Name", "1st Time Bounce"]
    ].head(20)
)
        print("=" * 60)
        
        # ADD CLAWBACK AMOUNT: 20% of Total Inc if 1st Time Bounce = Yes
        result_df["Clawback Amount"] = result_df.apply(
            lambda row: row["Total Inc"] * 0.20 if row["1st Time Bounce"] == "Yes" else 0,
            axis=1
        )
        
        # ADD FINAL COLUMN: Total Inc minus Clawback Amount, capped at 80000
        result_df["Final Amount"] = result_df.apply(
            lambda row: min(row["Total Inc"] - row["Clawback Amount"], 80000),
            axis=1
        )
        
        # Build column list in correct order
        output_columns = ["Code", "Name", "DOJ"]
        
        # Add optional RO columns if they exist
        optional_ro_columns = ["Status", "DOL", "Branch", "Region"]
        for col in optional_ro_columns:
            if col in result_df.columns:
                output_columns.append(col)
        
        # Add PHP Name (LO User name)
        output_columns.append("PHP Name")
        
        # Add disbursement columns
        output_columns.extend(["Self", "Connector", "Overall Disb", "^.60%"])
        
        # Add Total HL Disb (L) and calculation columns
        output_columns.extend(["Total HL Disb (L)", "MOB", "MOB Category", "Payout"])
        
        # Add FD and incentive columns  
        output_columns.extend(["FD", "FD Inc", "Total Inc", "1st Time Bounce", "Clawback Amount", "Final Amount"])
        
        # Select only columns that exist in result_df
        output_columns = [col for col in output_columns if col in result_df.columns]
        output_df = result_df[output_columns].copy()
        
        # Rename columns for output — use exact reference names
        column_rename_map = {
            "Code":             "Employee Code",
            "Name":             "Employee Name",
            "PHP Name":         "PHP Name",
            "Total HL Disb (L)": "Total HL Disb",
            "Payout":           "Payout (\u20b9)",
            "FD Inc":           "FD Inc (\u20b9)",
            "Total Inc":        "Total Inc (\u20b9)",
            "Clawback Amount":  "Clawback (\u20b9)",
            "Final Amount":     "Final Amount (\u20b9)",
        }
        output_df = output_df.rename(columns=column_rename_map)
        
        return output_df
    except Exception as e:
        raise ValueError(f"Error calculating payout: {e}")
