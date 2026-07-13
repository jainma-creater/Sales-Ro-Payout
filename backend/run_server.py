import sys
import traceback

try:
    from app import app
    print("✅ app.py imported successfully")
    print("Starting server...")
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=5000)
except Exception as e:
    print(f"❌ Error: {e}")
    traceback.print_exc()
