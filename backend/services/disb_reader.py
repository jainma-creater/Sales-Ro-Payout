import pandas as pd
from utils.validator import validate_disbursement_file, ValidationError


def load_disb(file_path):
    """
    Load and process disbursement data.

    Supports two file formats automatically:
      - Format A (raw dashboard): LO + ZONE columns — filters HL zone, groups by LO
      - Format B (summary/incentive): Code + Disbursement Self + Total Disb — uses directly

    Returns:
        DataFrame with [LO_Normalized, Total HL Disbursement, Self_Sourced_Total, Key_Partner_Total]
    """
    try:
        # Validate file and get the correct sheet name and format type
        sheet_name, fmt = validate_disbursement_file(file_path)

        # Read the sheet
        df = pd.read_excel(file_path, sheet_name=sheet_name)
        df.columns = [str(col).strip() for col in df.columns]

        # Build case-insensitive column lookup
        col_map = {col.lower(): col for col in df.columns}

        if fmt == "standard":
            print(f"[LOAD_DISB] Detected STANDARD format (LO+ZONE)")
            return _load_standard_format(df, col_map)
        else:
            print(f"[LOAD_DISB] Detected SUMMARY format (Code+Disb)")
            return _load_summary_format(df, col_map)

    except ValidationError:
        raise
    except Exception as e:
        raise ValidationError(f"Error loading disbursement file: {e}")


def _normalize_name(val):
    """Lowercase, strip, remove underscores and spaces for fuzzy name matching."""
    if pd.isna(val):
        return None
    return str(val).lower().strip().replace("_", "").replace(" ", "")


def _load_standard_format(df, col_map):
    """
    Format A: LO + ZONE + Total Disb (raw disbursement dashboard).
    Filters for HL zone, groups by LO, splits by SOURCE if available.
    Values are in RUPEES.
    """
    zone_col = col_map.get("zone")
    lo_col = col_map.get("lo")
    source_col = col_map.get("source")
    disb_col = col_map.get("total disb lka") or col_map.get("total disb")

    if not all([zone_col, lo_col, disb_col]):
        raise ValidationError(
            f"Standard format missing columns. Found: zone={zone_col}, lo={lo_col}, disb={disb_col}"
        )

    # Filter for HL zone only
    zone_values = df[zone_col].astype(str).str.strip()
    df_hl = df[zone_values.str.contains("HL", case=False, na=False)].copy()

    if df_hl.empty:
        return pd.DataFrame(columns=["LO_Normalized", "Total HL Disbursement", "Self_Sourced_Total", "Key_Partner_Total"])

    df_hl["LO_Normalized"] = df_hl[lo_col].astype(str).str.lower().str.strip()
    df_hl[disb_col] = pd.to_numeric(df_hl[disb_col], errors="coerce").fillna(0)

    if source_col and source_col in df_hl.columns:
        df_by_source = df_hl.groupby(["LO_Normalized", source_col]).agg({disb_col: "sum"}).reset_index()
        df_pivot = df_by_source.pivot_table(
            index="LO_Normalized", columns=source_col, values=disb_col, fill_value=0
        ).reset_index()
        df_pivot.columns.name = None

        df_result = pd.DataFrame({"LO_Normalized": df_pivot["LO_Normalized"]})
        df_result["Self_Sourced_Total"] = df_pivot.get("Self_Sourced", 0)
        df_result["Key_Partner_Total"] = df_pivot.get("Key_Partner", 0)
        df_result["Total HL Disbursement"] = df_result["Self_Sourced_Total"] + df_result["Key_Partner_Total"]
    else:
        df_result = df_hl.groupby("LO_Normalized").agg({disb_col: "sum"}).reset_index()
        df_result.columns = ["LO_Normalized", "Total HL Disbursement"]
        df_result["Self_Sourced_Total"] = df_result["Total HL Disbursement"]
        df_result["Key_Partner_Total"] = 0.0

    # Extract name part of LO for secondary name-based matching
    # e.g. "4615_razakabdul" → "razakabdul", "razakabdul_4615" → "razakabdul"
    def _extract_lo_name(lo):
        lo = str(lo).strip()
        if "_" in lo:
            parts = lo.split("_")
            for p in parts:
                if not p.isdigit():
                    return _normalize_name(p)
        if not lo.isdigit():
            return _normalize_name(lo)
        return None

    df_result["LO_Name"] = df_result["LO_Normalized"].apply(_extract_lo_name)
    return df_result[["LO_Normalized", "LO_Name", "Total HL Disbursement", "Self_Sourced_Total", "Key_Partner_Total"]]


def _load_summary_format(df, col_map):
    """
    Format B: Code + Disbursement Self + Disbursement amount (Connector) — summary/incentive file.
    Values are in LAKHS — multiplied by 100,000 to convert to RUPEES for the pipeline.
    Also stores LO User name for secondary name-based matching.
    """
    # Find code column
    code_col = (
        col_map.get("code") or col_map.get("employee code") or col_map.get("emp code")
    )

    # Find self disbursement column
    self_col = (
        col_map.get("disbursement self")
        or col_map.get("self")
        or col_map.get("total disb")
        or col_map.get("total disb lka")
    )

    # Find connector column
    connector_col = (
        col_map.get("disbursement amount (connector )")
        or col_map.get("disbursement amount (connector)")
        or col_map.get("connector")
    )

    # Find LO User name column for name matching (primary reference)
    lo_name_col = (
        col_map.get("lo user name") or col_map.get("lo user") or col_map.get("php id") or col_map.get("lo")
    )

    # Find FD count column DYNAMICALLY — matches any month (e.g. "April FD Count", "May FD Count", "Total FD", "FD Count")
    fd_col = None
    for raw_col, orig_col in col_map.items():
        # Priority 1: "total fd" exact
        if raw_col == "total fd":
            fd_col = orig_col
            break
        # Priority 2: any column containing "fd" and "count" (e.g. "April FD Count", "May FD Count")
        if "fd" in raw_col and "count" in raw_col:
            fd_col = orig_col
            break
        # Priority 3: column ending with " fd" or starting with "fd" (e.g. "Apr FD", "FD")
        if raw_col.endswith(" fd") or raw_col == "fd":
            fd_col = orig_col

    # Find bounce column
    bounce_col = col_map.get("1st time bounce")

    if not code_col:
        raise ValidationError("Summary format: could not find a Code/Employee Code column.")
    if not self_col:
        raise ValidationError("Summary format: could not find a disbursement amount column.")

    keep_cols = [c for c in [code_col, self_col, connector_col, lo_name_col, fd_col, bounce_col] if c]
    df = df[keep_cols].copy()

    # Convert numeric columns
    df[self_col] = pd.to_numeric(df[self_col], errors="coerce").fillna(0)
    if connector_col:
        df[connector_col] = pd.to_numeric(df[connector_col], errors="coerce").fillna(0)
    else:
        df["_connector"] = 0.0
        connector_col = "_connector"

    # Drop rows with no code
    df = df.dropna(subset=[code_col])
    df[code_col] = df[code_col].astype(str).str.strip()
    df = df[df[code_col].str.lower() != "nan"]

    # Group by Code (in case of duplicates)
    df_result = df.groupby(code_col).agg(
        Self_Sourced_Total=(self_col, "sum"),
        Key_Partner_Total=(connector_col, "sum"),
    ).reset_index()

    df_result["Total HL Disbursement"] = df_result["Self_Sourced_Total"] + df_result["Key_Partner_Total"]

    # CRITICAL: Summary file values are in LAKHS — convert to RUPEES for the pipeline
    print(f"[DISB_READER] Before multiplication - Self max: {df_result['Self_Sourced_Total'].max()}, Total max: {df_result['Total HL Disbursement'].max()}")
    
    df_result["Self_Sourced_Total"]   *= 100_000
    df_result["Key_Partner_Total"]    *= 100_000
    df_result["Total HL Disbursement"] *= 100_000
    
    print(f"[DISB_READER] After multiplication - Self max: {df_result['Self_Sourced_Total'].max()}, Total max: {df_result['Total HL Disbursement'].max()}")

    # Use the code as LO_Normalized so payout_engine can merge on Code_numeric
    df_result["LO_Normalized"] = df_result[code_col]

    # LO_Name for secondary name-based matching
    if lo_name_col and lo_name_col in df.columns:
        name_map = df.dropna(subset=[code_col]).set_index(code_col)[lo_name_col]
        name_map.index = name_map.index.astype(str).str.strip()
        df_result["LO_Name"] = df_result[code_col].map(name_map).apply(_normalize_name)
    else:
        df_result["LO_Name"] = None

    # FD Count from summary file
    if fd_col and fd_col in df.columns:
        fd_map = df.dropna(subset=[code_col]).set_index(code_col)[fd_col]
        fd_map.index = fd_map.index.astype(str).str.strip()
        df_result["FD_From_File"] = pd.to_numeric(
            df_result[code_col].map(fd_map), errors="coerce"
        ).fillna(0).astype(int)
    else:
        df_result["FD_From_File"] = 0

    # 1st Time Bounce from summary file
    if bounce_col and bounce_col in df.columns:
        bounce_map = df.dropna(subset=[code_col]).set_index(code_col)[bounce_col]
        bounce_map.index = bounce_map.index.astype(str).str.strip()
        raw = df_result[code_col].map(bounce_map).fillna("No")
        # Normalize: 'YES'/'yes'/'NO'/'no' → 'Yes'/'No'
        df_result["Bounce_From_File"] = raw.astype(str).str.strip().str.title().map(
            lambda v: "Yes" if v.lower() == "yes" else "No"
        )
    else:
        df_result["Bounce_From_File"] = "No"

    return df_result[["LO_Normalized", "LO_Name", "Total HL Disbursement",
                       "Self_Sourced_Total", "Key_Partner_Total",
                       "FD_From_File", "Bounce_From_File"]]
