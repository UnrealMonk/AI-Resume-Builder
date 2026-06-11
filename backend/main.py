from fastapi import FastAPI, Depends, File, Form, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from sqlalchemy.orm import Session
from dotenv import load_dotenv
from typing import Optional
import uvicorn

load_dotenv()

from database import Base, engine, get_db

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Resume Shapeshifter API", version="1.0.0")

import os

frontend_url = os.getenv("FRONTEND_URL", "http://localhost:3000")
origins = [url.strip() for url in frontend_url.split(",")]

# Setup CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,  # Frontend origin(s)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Dummy Pydantic models for MVP testing
class AnalyzeRequest(BaseModel):
    resume_text: str
    jd_text: str

from schemas import ResumeProfile, JobDescriptionProfile, GapAnalysis

class TailorRequest(BaseModel):
    parsed_resume: ResumeProfile
    jd_requirements: JobDescriptionProfile
    gaps: GapAnalysis

class ExportRequest(BaseModel):
    parsed_resume: ResumeProfile
    tailored_resume: ResumeProfile

@app.post("/api/v1/analyze")
async def analyze(
    jd_text: str = Form(...),
    resume_text: Optional[str] = Form(None),
    resume_file: Optional[UploadFile] = File(None),
    db: Session = Depends(get_db)
):
    """
    Parse inputs, extract JD requirements, calculate initial score, and identify gaps.
    """
    from services.document_parser import parse_document
    from prompts.jd_extraction import extract_jd
    from prompts.resume_parser import parse_resume_clean
    from prompts.scoring import score_resume
    
    # 1. Get raw resume text
    if resume_file and resume_file.filename:
        file_bytes = await resume_file.read()
        raw_resume = parse_document(file_bytes, resume_file.filename)
    elif resume_text:
        raw_resume = resume_text
    else:
        return {"error": "Must provide either resume_text or resume_file"}
        
    # 2. Extract structured data
    parsed_jd = await extract_jd(jd_text)
    parsed_resume = await parse_resume_clean(raw_resume)
    
    # 3. Score
    score = await score_resume(parsed_resume, parsed_jd)
    
    return {
        "parsed_resume": parsed_resume.model_dump(),
        "jd_requirements": parsed_jd.model_dump(),
        "original_score": {
            "overallScore": score.overallScore,
            "explanation": score.explanation
        },
        "gaps": score.gapAnalysis.model_dump()
    }

@app.post("/api/v1/tailor")
async def tailor(request: TailorRequest, db: Session = Depends(get_db)):
    """
    Rewrite resume bullets to align with the JD.
    """
    from prompts.tailor import tailor_resume
    from prompts.scoring import score_resume
    
    # 1. Generate tailored resume
    tailored_resume = await tailor_resume(request.parsed_resume, request.jd_requirements, request.gaps)
    
    # 2. Score the new tailored resume
    new_score = await score_resume(tailored_resume, request.jd_requirements)
    
    return {
        "tailored_resume": tailored_resume.model_dump(),
        "tailored_score": {
            "overallScore": new_score.overallScore,
            "explanation": new_score.explanation
        },
        "tailored_gaps": new_score.gapAnalysis.model_dump()
    }

from fastapi.responses import Response

@app.post("/api/v1/export-pdf")
async def export_pdf(request: ExportRequest):
    """
    Generate the side-by-side proof artifact (PDF) or just the tailored resume.
    """
    from services.pdf_generator import generate_pdf
    
    pdf_buffer = await generate_pdf(request.parsed_resume, request.tailored_resume)
    
    return Response(
        content=pdf_buffer.getvalue(), 
        media_type="application/pdf",
        headers={"Content-Disposition": "attachment; filename=Tailored_Resume.pdf"}
    )

@app.get("/")
def read_root():
    return {"message": "Resume Shapeshifter FastAPI is running"}

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
