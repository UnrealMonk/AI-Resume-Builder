from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(title="Resume Shapeshifter API", version="1.0.0")

# Setup CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # Frontend origin
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Dummy Pydantic models for MVP testing
class AnalyzeRequest(BaseModel):
    resume_text: str
    jd_text: str

class TailorRequest(BaseModel):
    parsed_resume: dict
    jd_requirements: dict

class ExportRequest(BaseModel):
    original_resume: dict
    tailored_resume: dict
    scores: dict
    gaps: list

@app.post("/api/v1/analyze")
async def analyze(request: AnalyzeRequest):
    """
    Parse inputs, extract JD requirements, calculate initial score, and identify gaps.
    """
    return {
        "parsed_resume": {},
        "jd_requirements": {},
        "original_score": {"overallScore": 0, "explanation": "Pending implementation"},
        "gaps": []
    }

@app.post("/api/v1/tailor")
async def tailor(request: TailorRequest):
    """
    Rewrite resume bullets to align with the JD.
    """
    return {
        "tailored_resume": {
            "summary": "",
            "experience": []
        },
        "tailored_score": {"overallScore": 0, "explanation": "Pending implementation"}
    }

@app.post("/api/v1/export-pdf")
async def export_pdf(request: ExportRequest):
    """
    Generate the side-by-side proof artifact (PDF).
    """
    return {"status": "export endpoint ready"}

@app.get("/")
def read_root():
    return {"message": "Resume Shapeshifter FastAPI is running"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
