from fastapi import FastAPI, File, UploadFile, Form, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import FileResponse, HTMLResponse
import shutil
import os
from datetime import datetime

from services.ro_reader import load_ro
from services.disb_reader import load_disb
from services.policy_reader import load_policy
from services.payout_engine import calculate_payout
from services.excel_export import export_payout_report, get_latest_output_file
from services.bounce_reader import load_bounce
from utils.validator import ValidationError

app = FastAPI(title="Sales RO Payout Calculator")

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# Setup templates
templates = Jinja2Templates(directory="templates")

# Temporary storage for uploaded files
UPLOAD_DIR = "input"
os.makedirs(UPLOAD_DIR, exist_ok=True)


@app.get("/", response_class=HTMLResponse)
def home():
    """Serve the upload page"""
    with open("templates/index.html", "r") as f:
        return f.read()


@app.post("/api/calculate")
async def calculate_payout_api(
    ro_file: UploadFile = File(...),
    policy_file: UploadFile = File(...),
    disb_file: UploadFile = File(...),
    bounce_file: UploadFile | None = File(None),
    reference_date: str = Form(...)
):
    """
    Calculate payout from uploaded files
    
    Args:
        ro_file: RO Master Excel file
        policy_file: Policy Excel file
        disb_file: Disbursement Excel file
        reference_date: Reference date (YYYY-MM-DD)
    
    Returns:
        Success message with output file path
    """
    temp_files = {}
    
    try:
        # Convert reference date format from YYYY-MM-DD to DD-MMM-YYYY
        ref_date_obj = datetime.strptime(reference_date, "%Y-%m-%d")
        ref_date_str = ref_date_obj.strftime("%d-%b-%Y")
        
        # Save uploaded files temporarily
        ro_path = os.path.join(UPLOAD_DIR, f"ro_{datetime.now().timestamp()}.xlsx")
        policy_path = os.path.join(UPLOAD_DIR, f"policy_{datetime.now().timestamp()}.xlsx")
        disb_path = os.path.join(UPLOAD_DIR, f"disb_{datetime.now().timestamp()}.xlsx")
        bounce_path = None
        if bounce_file is not None:
            bounce_path = os.path.join(UPLOAD_DIR, f"bounce_{datetime.now().timestamp()}.xlsx")
        
        temp_files = {
            "ro": ro_path,
            "policy": policy_path,
            "disb": disb_path
        }
        if bounce_path:
            temp_files["bounce"] = bounce_path
        
        # Write uploaded files
        with open(ro_path, "wb") as f:
            shutil.copyfileobj(ro_file.file, f)
        
        with open(policy_path, "wb") as f:
            shutil.copyfileobj(policy_file.file, f)
        
        with open(disb_path, "wb") as f:
            shutil.copyfileobj(disb_file.file, f)

        if bounce_file is not None and bounce_path is not None:
            with open(bounce_path, "wb") as f:
                shutil.copyfileobj(bounce_file.file, f)
        
        # Load data from files
        ro_df = load_ro(ro_path)
        policy_df = load_policy(policy_path)
        disb_df = load_disb(disb_path)
        bounce_df = None
        if bounce_path is not None:
            bounce_df = load_bounce(bounce_path)
        
        # Load the optional FD worksheet from the disbursement workbook.
        try:
            import pandas as pd
            workbook = pd.ExcelFile(disb_path)
            fd_sheet = next(
                (sheet for sheet in workbook.sheet_names if "fd" in str(sheet).lower()),
                None,
            )
            if fd_sheet is None:
                fd_df = None
            else:
                fd_df = pd.read_excel(disb_path, sheet_name=fd_sheet)
                fd_df.columns = [str(col).strip() if isinstance(col, str) else str(col) for col in fd_df.columns]
        except Exception:
            # If an FD worksheet is not available, payout calculation proceeds without FD incentive.
            fd_df = None
        
        # Calculate payout
        payout_df = calculate_payout(ro_df, disb_df, policy_df, ref_date_str, fd_df=fd_df, bounce_df=bounce_df)
        
        # Export to Excel (timestamped to avoid file-lock errors)
        output_path = export_payout_report(payout_df)
        output_filename = os.path.basename(output_path)

        # Build summary stats for the UI
        payout_col = next(
            (c for c in payout_df.columns if 'payout' in c.lower() or 'Payout' in c),
            None
        )
        total_employees = len(payout_df)
        employees_with_payout = 0
        total_payout_val = 0.0
        if payout_col:
            employees_with_payout = int((payout_df[payout_col] > 0).sum())
            total_payout_val = float(payout_df[payout_col].sum())
        
        return {
            "status": "success",
            "message": "Payout calculated successfully",
            "output_file": output_filename,
            "stats": {
                "total_employees": total_employees,
                "employees_with_payout": employees_with_payout,
                "total_payout_formatted": f"{total_payout_val:,.0f}"
            }
        }
    
    except ValidationError as ve:
        raise HTTPException(status_code=400, detail=str(ve))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing files: {str(e)}")
    finally:
        # Clean up temporary files
        for file_path in temp_files.values():
            if os.path.exists(file_path):
                try:
                    os.remove(file_path)
                except Exception:
                    pass


@app.get("/api/download")
def download_report():
    """Download the most recently generated payout report"""
    file_path = get_latest_output_file()
    
    if not file_path or not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="Report file not found. Please generate a report first.")
    
    filename = os.path.basename(file_path)
    return FileResponse(
        path=file_path,
        filename=filename,
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )


@app.get("/health")
def health_check():
    """Health check endpoint"""
    return {"status": "ok"}
