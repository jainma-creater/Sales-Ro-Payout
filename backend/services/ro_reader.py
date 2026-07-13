import pandas as pd
from utils.validator import validate_ro_file, find_ro_sheet, ValidationError


def load_ro(file_path):
    """
    Load and validate RO Master file
    
    Args:
        file_path: Path to RO Master Excel file
    
    Returns:
        DataFrame with Code, DOJ, and Name/LO User name
    
    Raises:
        ValidationError: If file validation fails
    """
    try:
        # Dynamically find the correct sheet (returns standardized column names)
        sheet_name, df = find_ro_sheet(file_path)
        
        # Validate required columns
        validate_ro_file(df)
        
        # Select columns - include optional columns if they exist
        columns_to_return = ["Code", "DOJ"]
        optional_columns = ["Name", "Status", "DOL", "Branch", "Region", "Source", "LO User name", "PHP ID", "Role"]
        
        for col in optional_columns:
            if col in df.columns:
                columns_to_return.append(col)
        
        return df[columns_to_return]
    except ValidationError:
        raise
    except Exception as e:
        raise ValidationError(f"Error loading RO file: {e}")
