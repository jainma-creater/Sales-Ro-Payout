import pandas as pd
import os
import shutil
from datetime import datetime
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter


def export_payout_report(payout_df, output_path=None):
    if output_path is None:
        from datetime import datetime
        ts = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_path = f"output/Payout_Report_{ts}.xlsx"
    """
    Export payout calculation to Excel with professional formatting
    
    Args:
        payout_df: Payout DataFrame
        output_path: Output file path
    
    Returns:
        str: Output file path
    """
    try:
        # Create output directory if it doesn't exist
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        
        # Prepare DataFrame
        export_df = payout_df.copy()

        # ── Disbursement columns: Smart scaling - handle both rupees and pre-scaled values ────
        # If disbursement values are too small (< 1), they might not have been multiplied yet
        disb_lakh_cols = ['Self', 'Connector', 'Overall Disb', '^.60%', 'Total HL Disb']
        for col in disb_lakh_cols:
            if col in export_df.columns:
                col_values = pd.to_numeric(export_df[col], errors='coerce').fillna(0)
                col_max = col_values.max()
                
                # If values are too small (max < 100), multiply by 100,000 first
                # This handles files that weren't multiplied in disb_reader
                if col_max > 0 and col_max < 100:
                    col_values = col_values * 100_000
                
                # Now convert rupees to lakhs for display and round to 2 decimals
                export_df[col] = (col_values / 100_000).round(2)

        # ── Individual rupee columns: 2 decimals ──────────────────────────────────────────
        individual_rupee_cols = ['Payout (₹)', 'Payout', 'FD Inc (₹)', 'FD Inc',
                                'Clawback (₹)', 'Clawback Amount']
        for col in individual_rupee_cols:
            if col in export_df.columns:
                col_values = pd.to_numeric(export_df[col], errors='coerce').fillna(0)
                
                # If values are too small (like 0.000018), multiply by 100,000 first
                # This handles misscaled payout values
                if col_values.max() > 0 and col_values.max() < 100 and col_values.max() > 0.000001:
                    col_values = col_values * 100_000
                
                export_df[col] = col_values.round(2)
        
        # ── Total rupee columns: integers (no decimals) ───────────────────────────────────
        total_rupee_cols = ['Total Inc (₹)', 'Total Inc', 'Final Amount (₹)', 'Final Amount']
        for col in total_rupee_cols:
            if col in export_df.columns:
                col_values = pd.to_numeric(export_df[col], errors='coerce').fillna(0)
                
                # If values are too small, multiply by 100,000 first
                if col_values.max() > 0 and col_values.max() < 100 and col_values.max() > 0.000001:
                    col_values = col_values * 100_000
                
                export_df[col] = col_values.round(0).astype(int)

        # ── DOJ format ───────────────────────────────────────────────────────
        if 'DOJ' in export_df.columns:
            try:
                export_df['DOJ'] = pd.to_datetime(export_df['DOJ'], errors='coerce').dt.strftime('%d-%b-%y')
            except Exception:
                pass

        # ── DOL: blank out NaT/NaN values ────────────────────────────────────
        if 'DOL' in export_df.columns:
            try:
                dol_dt = pd.to_datetime(export_df['DOL'], errors='coerce')
                export_df['DOL'] = dol_dt.dt.strftime('%d-%b-%y').where(dol_dt.notna(), other='')
            except Exception:
                export_df['DOL'] = export_df['DOL'].fillna('')

        # ── Rename columns to match reference format ──────────────────────────
        column_rename_map = {
            'Employee Code':  'Code',
            'Employee Name':  'Name',
            'PHP Name':       'LO User name',
            'Self':           'Disbursement Self',
            'Connector':      'Disbursement amount (Connector )',
            'Overall Disb':   'Total Disb',
            '^.60%':          'Connector of the Total 60%',
            'Total HL Disb':  'Incentive Disbursement',
            'Payout (₹)':     'Disb Incentive',
            'Payout':         'Disb Incentive',
            'FD':             'Total FD',
            'FD Inc (₹)':     'FD Incentive',
            'FD Inc':         'FD Incentive',
            'Total Inc (₹)':  'Total Incentive',
            'Total Inc':      'Total Incentive',
            '1st Time Bounce':'1st Time Bounce',
            'Claback':        '1st Time Bounce',
            'Clawback (₹)':   'Clawback 20%',
            'Clawback Amount':'Clawback 20%',
            'Final Amount (₹)':'Grand Incentive Total -Capped Rs-80000/-',
            'Final Amount':   'Grand Incentive Total -Capped Rs-80000/-',
        }
        export_df = export_df.rename(columns=column_rename_map)
        
        # Write to temporary file first (must use .xlsx extension for ExcelWriter), then move to final
        base, ext = os.path.splitext(output_path)
        if not ext:
            ext = '.xlsx'
        temp_path = base + '_temp' + ext
        
        # Remove temp file if it exists
        if os.path.exists(temp_path):
            try:
                os.remove(temp_path)
            except:
                pass
        
        with pd.ExcelWriter(temp_path, engine='openpyxl') as writer:
            export_df.to_excel(writer, sheet_name='Payout Report', index=False)
            
            # Get workbook and worksheet
            workbook = writer.book
            worksheet = writer.sheets['Payout Report']
            
            # Define styles
            header_fill = PatternFill(start_color="366092", end_color="366092", fill_type="solid")
            header_font = Font(bold=True, color="FFFFFF", size=11)
            border = Border(
                left=Side(style='thin'),
                right=Side(style='thin'),
                top=Side(style='thin'),
                bottom=Side(style='thin')
            )
            center_align = Alignment(horizontal='center', vertical='center', wrap_text=True)
            currency_format = '₹#,##0.00'
            decimal_format = '0.00'
            integer_format = '0'
            
            # Format header row
            for cell in worksheet[1]:
                cell.fill = header_fill
                cell.font = header_font
                cell.alignment = center_align
                cell.border = border
            
            # Format data rows
            for row_num, row in enumerate(worksheet.iter_rows(min_row=2, max_row=worksheet.max_row), 2):
                for col_num, cell in enumerate(row, 1):
                    cell.border = border
                    cell.alignment = Alignment(horizontal='left', vertical='center')
                    
                    # Get column header to determine formatting
                    col_header = worksheet.cell(1, col_num).value

                    # Disbursement columns shown in Lakhs (2 decimal places)
                    lakh_columns = ['Disbursement Self', 'Disbursement amount (Connector )',
                                    'Total Disb', 'Connector of the Total 60%', 'Incentive Disbursement']
                    # Individual rupee columns (2 decimal places)
                    individual_rupee_cols = ['Disb Incentive', 'FD Incentive', 'Clawback 20%']
                    # Total rupee columns (integers - no decimals)
                    total_rupee_cols = ['Total Incentive', 'Grand Incentive Total -Capped Rs-80000/-']

                    if col_header in lakh_columns:
                        cell.number_format = '0.00'
                        cell.alignment = Alignment(horizontal='right', vertical='center')
                    elif col_header in individual_rupee_cols:
                        cell.number_format = '0.00'
                        cell.alignment = Alignment(horizontal='right', vertical='center')
                    elif col_header in total_rupee_cols:
                        cell.number_format = '0'
                        cell.alignment = Alignment(horizontal='right', vertical='center')
                    elif col_header == 'MOB':
                        cell.number_format = '0'
                        cell.alignment = Alignment(horizontal='center', vertical='center')
                    elif col_header == 'Total FD':
                        cell.number_format = '0'
                        cell.alignment = Alignment(horizontal='center', vertical='center')
            
            # Auto-adjust column widths based on content
            for col_num, column_cells in enumerate(worksheet.columns, 1):
                max_length = 0
                column_letter = get_column_letter(col_num)
                for cell in column_cells:
                    try:
                        if len(str(cell.value)) > max_length:
                            max_length = len(str(cell.value))
                    except:
                        pass
                adjusted_width = min(max_length + 2, 30)
                worksheet.column_dimensions[column_letter].width = adjusted_width
        
        # Move temp file to final output (temp is always unique so no lock conflict)
        shutil.move(temp_path, output_path)
        
        return output_path
    except Exception as e:
        raise ValueError(f"Error exporting payout report: {e}")


def get_latest_output_file():
    """Return the most recently generated payout report in the output folder."""
    import glob
    files = glob.glob("output/Payout_Report_*.xlsx")
    if not files:
        # Fall back to legacy name
        legacy = "output/Payout_Report.xlsx"
        return legacy if os.path.exists(legacy) else None
    return max(files, key=os.path.getmtime)
