import pandas as pd
from utils.validator import validate_policy_file, ValidationError


def load_policy(file_path):
    """
    Load and validate policy file
    Policy table typically starts at row 9-10 with headers:
    Slab, < 3 MOB, > 3 MOB
    
    Args:
        file_path: Path to policy Excel file
    
    Returns:
        DataFrame with policy slabs (From, To, <3 MOB, >3 MOB)
    
    Raises:
        ValidationError: If file validation fails
    """
    try:
        policy_data = []
        workbook = pd.ExcelFile(file_path)

        for sheet_name in workbook.sheet_names:
            df = pd.read_excel(file_path, sheet_name=sheet_name, header=None)
            for _, row in df.iterrows():
                values = [value for value in row.tolist() if pd.notna(value)]
                if len(values) < 2:
                    continue

                slab = str(values[0]).strip()
                try:
                    if "+" in slab:
                        from_val = float(slab.replace("+", "").strip())
                        to_val = float("inf")
                    elif "-" in slab:
                        from_text, to_text = slab.split("-", 1)
                        from_val = float(from_text.strip())
                        to_val = float(to_text.strip())
                    else:
                        continue
                except ValueError:
                    continue

                def as_rate(value):
                    try:
                        return float(value) if str(value).upper() != "NA" else 0.0
                    except (TypeError, ValueError):
                        return 0.0

                policy_data.append({
                    "From": from_val,
                    "To": to_val,
                    "<3 MOB": as_rate(values[1]),
                    ">3 MOB": as_rate(values[2]) if len(values) > 2 else 0.0,
                })

            if policy_data:
                break
        
        if not policy_data:
            raise ValidationError("No valid policy slab data found in file")
        
        policy_df = pd.DataFrame(policy_data)
        
        # Validate
        validate_policy_file(policy_df)
        
        return policy_df
    except ValidationError:
        raise
    except Exception as e:
        raise ValidationError(f"Error loading policy file: {e}")


def get_policy_rate(amount, mob_category, policy_df):
    """
    Get applicable policy rate for given amount and MOB category
    
    Args:
        amount: Disbursement amount (in rupees, will be converted to lakhs)
        mob_category: "<3 MOB" or ">3 MOB"
        policy_df: Policy DataFrame
    
    Returns:
        float: Applicable policy rate
    """
    try:
        # Convert amount from rupees to lakhs (1 Lakh = 100,000)
        amount_lakhs = round(float(amount) / 100000, 2)
        
        # Find applicable slab
        applicable_row = policy_df[
            (policy_df["From"] <= amount_lakhs) & 
            (policy_df["To"] >= amount_lakhs)
        ]
        
        if applicable_row.empty:
            return 0
        
        rate = applicable_row.iloc[0][mob_category]
        
        # Handle "NA" values
        if pd.isna(rate) or rate == "NA":
            return 0
        
        return float(rate)
    except Exception:
        return 0
