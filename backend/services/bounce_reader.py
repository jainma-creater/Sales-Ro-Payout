import pandas as pd
from utils.validator import ValidationError


def _normalize_name(value):
    if pd.isna(value):
        return None

    return (
        str(value)
        .lower()
        .strip()
        .replace("_", "")
        .replace(" ", "")
    )


def load_bounce(file_path):
    try:
        aliases = {
            "code": {"code", "employee code", "emp code"},
            "name": {"name", "lo user name", "php id", "lo", "employee"},
            "flag": {"bounce", "1st time bounce", "bounce flag", "collection", "clawback", "remark"},
        }
        workbook = pd.ExcelFile(file_path)

        for sheet_name in workbook.sheet_names:
            df = pd.read_excel(file_path, sheet_name=sheet_name)
            df.columns = [str(column).strip() for column in df.columns]
            columns = {column.lower(): column for column in df.columns}
            code_col = next((columns[name] for name in aliases["code"] if name in columns), None)
            name_col = next((columns[name] for name in aliases["name"] if name in columns), None)
            flag_col = next((columns[name] for name in aliases["flag"] if name in columns), None)
            if code_col is None and name_col is None:
                continue

            records = []
            for _, row in df.iterrows():
                flag = row[flag_col] if flag_col else "Yes"
                if flag_col and str(flag).strip().lower() in {"", "nan", "no", "n", "false", "0"}:
                    continue

                code = pd.to_numeric(row[code_col], errors="coerce") if code_col else None
                raw_name = row[name_col] if name_col else None
                if name_col and pd.notna(raw_name):
                    parts = str(raw_name).strip().split("_")
                    embedded_code = next((part for part in parts if part.isdigit()), None)
                    if pd.isna(code) and embedded_code is not None:
                        code = int(embedded_code)
                    raw_name = next((part for part in parts if not part.isdigit()), raw_name)

                if pd.isna(code) if code is not None else True:
                    code = None
                else:
                    code = int(code)
                name = _normalize_name(raw_name)
                if code is not None or name:
                    records.append({"Bounce_Code": code, "Bounce_Name": name, "Bounce_From_File": "Yes"})

            if records:
                return pd.DataFrame(records)

        raise ValidationError("No collection records with an employee code or name were found.")

    except ValidationError:
        raise
    except Exception as e:
        raise ValidationError(f"Bounce Load Error : {e}")
