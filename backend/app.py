from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel
import shutil
import os
import uuid
from fpdf import FPDF

# Internal imports
from model.summarizer import summarize_text, transcribe_audio, device_name
from utils.extract_pdf import extract_text_from_pdf
from utils.extract_docx import extract_text_from_docx

app = FastAPI(title="AI Notes Summarizer")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

TEMP_DIR = "backend/temp"
os.makedirs(TEMP_DIR, exist_ok=True)

class TextRequest(BaseModel):
    text: str
    length: str = "medium"
    format: str = "paragraph"


@app.get("/health")
def health_check():
    return {
        "status": "active",
        "device": device_name,
        "model": "t5-base + whisper"
    }


@app.post("/summarize")
async def summarize_endpoint(
    text: str = Form(None),
    file: UploadFile = File(None),
    length: str = Form("medium"),
    format_type: str = Form("paragraph")
):
    """
    Handles text input, PDF/DOCX/TXT files, and Audio files.
    """

    processed_text = ""

    # If file uploaded
    if file:
        file_ext = file.filename.split(".")[-1].lower()
        file_path = os.path.join(TEMP_DIR, f"{uuid.uuid4()}.{file_ext}")

        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        try:
            if file_ext == "pdf":
                processed_text = extract_text_from_pdf(file_path)
            elif file_ext == "docx":
                processed_text = extract_text_from_docx(file_path)
            elif file_ext == "txt":
                with open(file_path, "r", encoding="utf-8") as f:
                    processed_text = f.read()
            elif file_ext in ["mp3", "wav", "m4a"]:
                processed_text = transcribe_audio(file_path)
            else:
                raise HTTPException(status_code=400, detail="Unsupported file format")
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)

    elif text:  # If raw text
        processed_text = text
    else:
        raise HTTPException(status_code=400, detail="No input provided")

    if not processed_text.strip():
        raise HTTPException(status_code=422, detail="Could not extract text.")

    # Summarize
    import time
    start = time.time()
    summary = summarize_text(processed_text, length, format_type)
    duration = round(time.time() - start, 2)

    return {
        "summary": summary,
        "original_length": len(processed_text),
        "processing_time": duration
    }


@app.post("/export")
async def export_summary(summary: str = Form(...), format: str = Form(...)):
    filename = f"summary_{uuid.uuid4()}.{format}"
    filepath = os.path.join(TEMP_DIR, filename)

    if format == "pdf":
        pdf = FPDF()
        pdf.add_page()
        pdf.set_font("Arial", size=12)

        clean = summary.encode('latin-1', 'replace').decode('latin-1')
        pdf.multi_cell(0, 10, clean)
        pdf.output(filepath)

    elif format == "txt":
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(summary)

    else:
        raise HTTPException(status_code=400, detail="Unsupported export format")

    return FileResponse(filepath, filename=f"AI_Summary.{format}", media_type="application/octet-stream")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app:app", host="0.0.0.0", port=8000, reload=True)
