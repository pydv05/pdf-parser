from dotenv import load_dotenv
load_dotenv()

from fastapi import FastAPI, UploadFile, File, Form
from fastapi.responses import JSONResponse
import json
import os
import uuid

from .engine import run_extraction


app = FastAPI(title="PDF Extraction Engine")


@app.get("/")
def root():
    return {"message": "PDF Extraction Engine is running 🚀"}


@app.post("/extract/")
async def extract_pdf(
    file: UploadFile = File(...),
    schema: str = Form(...)
):
    temp_file_path = None

    try:
        # Generate safe unique filename
        temp_file_path = f"temp_{uuid.uuid4().hex}.pdf"

        # Save uploaded PDF
        with open(temp_file_path, "wb") as f:
            f.write(await file.read())

        # Parse schema safely
        try:
            schema_dict = json.loads(schema)
        except json.JSONDecodeError:
            return JSONResponse(
                content={"success": False, "error": "Invalid JSON schema"},
                status_code=400
            )

        # Run extraction
        result = run_extraction(temp_file_path, schema_dict)

        return JSONResponse(content={
            "success": True,
            "data": result
        })

    except Exception as e:
        return JSONResponse(
            content={"success": False, "error": str(e)},
            status_code=500
        )

    finally:
        # Always cleanup temp file
        if temp_file_path and os.path.exists(temp_file_path):
            os.remove(temp_file_path)