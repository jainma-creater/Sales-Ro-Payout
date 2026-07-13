from datetime import datetime
from dateutil.relativedelta import relativedelta
import pandas as pd


def calculate_mob(doj_str, reference_date_str):
    """
    Calculate Months on Book (MOB)
    
    Args:
        doj_str: Date of Joining (can be in multiple formats)
        reference_date_str: Reference date as string (format: DD-MMM-YYYY or YYYY-MM-DD)
    
    Returns:
        int: Months on Book
    """
    try:
        # Handle Timestamp objects from pandas/Excel
        if hasattr(doj_str, 'strftime'):
            doj = doj_str
        else:
            doj_str = str(doj_str).strip()
            # Try multiple date formats
            date_formats = ['%d-%b-%Y', '%Y-%m-%d', '%Y-%m-%d %H:%M:%S', '%m/%d/%Y']
            doj = None
            for fmt in date_formats:
                try:
                    doj = pd.to_datetime(doj_str, format=fmt)
                    break
                except:
                    continue
            
            if doj is None:
                doj = pd.to_datetime(doj_str)  # Let pandas infer the format
        
        # Handle reference date
        if reference_date_str.startswith(('19', '20')):  # YYYY-MM-DD format
            reference_date = pd.to_datetime(reference_date_str, format='%Y-%m-%d')
        else:  # DD-MMM-YYYY format
            reference_date = pd.to_datetime(reference_date_str, format='%d-%b-%Y')
        
        mob = (reference_date.year - doj.year) * 12 + (reference_date.month - doj.month)
        return max(0, mob)
    except Exception as e:
        raise ValueError(f"Error calculating MOB for {doj_str}: {e}")


def get_mob_category(mob):
    """
    Determine MOB category
    
    Args:
        mob: Months on Book
    
    Returns:
        str: "<3 MOB" or ">3 MOB"
    """
    if mob < 3:
        return "<3 MOB"
    else:
        return ">3 MOB"
