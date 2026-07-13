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
        # Read the entire sheet
        df = pd.read_excel(file_path)
        
        # Find the policy table (typically starts at row 12 with slab data)
        policy_data = []
        
        for idx, row in df.iterrows():
            # Look for rows with numeric values that match policy pattern
            if idx >= 12:  # Skip header rows
                first_col = str(row.iloc[0])
                # Check if it looks like a slab range (e.g., "10 - 14.99" or "75+")
                if '-' in first_col or '+' in first_col:
                    try:
                        # Extract From and To values from slab description
                        slab = first_col.strip()
                        if '+' in slab:
                            from_val = float(slab.replace('+', '').strip())
                            to_val = 9999
                        else:
                            parts = slab.split('-')
                            from_val = float(parts[0].strip())
                            to_val = float(parts[1].strip())
                        
                        # Get rates from other columns
                        col2_val = row.iloc[1]  # < 3 MOB
                        col3_val = row.iloc[2]  # > 3 MOB
                        
                        # Convert to numeric, handling NA values
                        try:
                            mob_lt3 = float(col2_val) if pd.notna(col2_val) and str(col2_val).upper() != 'NA' else 0
                        except:
                            mob_lt3 = 0
                        
                        try:
                            mob_gt3 = float(col3_val) if pd.notna(col3_val) and str(col3_val).upper() != 'NA' else 0
                        except:
                            mob_gt3 = 0
                        
                        policy_data.append({
                            'From': from_val,
                            'To': to_val,
                            '<3 MOB': mob_lt3,
                            '>3 MOB': mob_gt3
                        })
                    except Exception:
                        # Skip rows that don't match expected format
                        continue
        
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