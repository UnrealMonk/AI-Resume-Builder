from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any

class ExperienceEntry(BaseModel):
    company: str
    title: str
    startDate: Optional[str] = None
    endDate: Optional[str] = None
    bullets: List[str]

class ProjectEntry(BaseModel):
    name: str
    description: str
    bullets: List[str]

class EducationEntry(BaseModel):
    institution: str
    degree: str
    endDate: Optional[str] = None

class CertificationEntry(BaseModel):
    name: str
    issuer: str
    date: Optional[str] = None

class ResumeProfile(BaseModel):
    contact: Dict[str, Any]
    summary: str
    skills: List[str]
    experience: List[ExperienceEntry]
    projects: List[ProjectEntry]
    education: List[EducationEntry]
    certifications: List[CertificationEntry]

class JobDescriptionProfile(BaseModel):
    jobTitle: str
    company: Optional[str] = None
    requiredSkills: List[str]
    preferredSkills: List[str]
    responsibilities: List[str]
    qualifications: List[str]
    tools: List[str]
    keywords: List[str]
    seniorityLevel: str
    domainSignals: List[str]

class GapAnalysis(BaseModel):
    missingSkills: List[str]
    weakEvidence: List[str]
    recommendations: List[str]

class MatchScore(BaseModel):
    overallScore: int
    explanation: str
    gapAnalysis: GapAnalysis