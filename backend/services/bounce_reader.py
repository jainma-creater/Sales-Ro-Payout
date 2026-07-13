import pandas as pd
from utils.validator import ValidationError


def _normalize_name(val):
    if pd.isna(val):
        return None
    return str(val).lower().strip().replace("_", "").replace(" ", "")


def load_bounce(file_path):
    """Load a bounce file and normalize it into code/name keyed flags."""
    try:
        xls = pd.ExcelFile(file_path)

        for sheet_name in xls.sheet_names:
            try:
                df = pd.read_excel(file_path, sheet_name=sheet_name)
                df.columns = [str(col).strip() for col in df.columns]
                col_map = {col.lower(): col for col in df.columns}

                code_col = col_map.get("code") or col_map.get("employee code") or col_map.get("emp code")
                name_col = col_map.get("name") or col_map.get("lo user name") or col_map.get("php id") or col_map.get("lo")
                bounce_col = (
                    col_map.get("1st time bounce")
                    or col_map.get("bounce")
                    or col_map.get("bounce flag")
                    or col_map.get("clawback")
                )

                inferred_name_col = name_col
                if inferred_name_col is None:
                    for candidate in df.columns:
                        series = df[candidate].dropna().astype(str).str.strip()
                        if not series.empty and series.ne("").any():
                            inferred_name_col = candidate
                            break

                if not bounce_col and inferred_name_col is None and code_col is None:
                    continue

                keep_cols = [c for c in [code_col, inferred_name_col, bounce_col] if c]
                df = df[keep_cols].copy() if keep_cols else df.copy()
                df = df.dropna(how="all")

                if code_col:
                    df[code_col] = pd.to_numeric(df[code_col], errors="coerce")
                if inferred_name_col:
                    df[inferred_name_col] = df[inferred_name_col].apply(_normalize_name)

                if bounce_col:
                    raw = df[bounce_col].astype(str).str.strip().str.lower()
                    df["Bounce_From_File"] = raw.map(lambda v: "Yes" if v in {"yes", "y", "1", "true"} else "No")
                else:
                    df["Bounce_From_File"] = "Yes"

                records = []
                for _, row in df.iterrows():
                    code_val = row[code_col] if code_col else None
                    name_val = row[inferred_name_col] if inferred_name_col else None
                    if pd.isna(code_val) and not name_val:
                        continue
                    records.append({
                        "Bounce_Code": int(code_val) if code_col and pd.notna(code_val) else None,
                        "Bounce_Name": name_val,
                        "Bounce_From_File": row["Bounce_From_File"],
                    })

                if not records:
                    continue

                bounce_df = pd.DataFrame(records)
                if "Bounce_Code" in bounce_df.columns and bounce_df["Bounce_Code"].notna().any():
                    bounce_df = bounce_df.dropna(subset=["Bounce_Code"]).drop_duplicates(subset=["Bounce_Code"], keep="last")
                    bounce_df["Bounce_Code"] = bounce_df["Bounce_Code"].astype(int)
                if "Bounce_Name" in bounce_df.columns and bounce_df["Bounce_Name"].notna().any():
                    bounce_df = bounce_df.dropna(subset=["Bounce_Name"]).drop_duplicates(subset=["Bounce_Name"], keep="last")

                return bounce_df

            except Exception:
                continue

        raise ValidationError("Could not find a valid bounce column (1st Time Bounce / Bounce / Clawback) in the bounce file")

    except ValidationError:
        raise
    except Exception as e:
        raise ValidationError(f"Error loading bounce file: {e}")