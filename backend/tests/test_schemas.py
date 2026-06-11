import pytest
from pydantic import ValidationError
from backend.schemas import ResumeProfile, JobDescriptionProfile, GapAnalysis, MatchScore

def test_resume_profile_valid():
    data = {
        "contact": {"name": "Test User", "email": "test@example.com", "phone": "1234567890"},
        "summary": "Experienced engineer",
        "skills": ["Python", "FastAPI"],
        "experience": [
            {
                "company": "Tech Corp",
                "title": "Software Engineer",
                "startDate": "Jan 2020",
                "endDate": "Present",
                "bullets": ["Developed features", "Fixed bugs"]
            }
        ],
        "projects": [],
        "education": [
            {
                "institution": "University",
                "degree": "B.S. Computer Science",
                "endDate": "May 2019"
            }
        ],
        "certifications": []
    }
    
    profile = ResumeProfile(**data)
    assert profile.contact["name"] == "Test User"
    assert len(profile.experience) == 1
    assert profile.experience[0].title == "Software Engineer"

def test_resume_profile_invalid():
    # Missing required 'contact' field
    data = {
        "summary": "Experienced engineer",
        "skills": ["Python", "FastAPI"],
        "experience": [],
        "projects": [],
        "education": [],
        "certifications": []
    }
    
    with pytest.raises(ValidationError):
        ResumeProfile(**data)

def test_jd_profile_valid():
    data = {
        "jobTitle": "Backend Developer",
        "company": "Startup Inc",
        "requiredSkills": ["Python", "Docker"],
        "preferredSkills": ["Kubernetes"],
        "responsibilities": ["Build APIs", "Scale systems"],
        "qualifications": ["3+ years experience"],
        "tools": ["Git", "Jira"],
        "keywords": ["backend", "api"],
        "seniorityLevel": "Mid",
        "domainSignals": ["SaaS"]
    }
    
    jd = JobDescriptionProfile(**data)
    assert jd.jobTitle == "Backend Developer"
    assert "Python" in jd.requiredSkills

def test_gap_analysis_valid():
    data = {
        "missingSkills": ["Kubernetes"],
        "weakEvidence": ["Cloud deployments"],
        "recommendations": ["Add more details about Docker usage"]
    }
    
    gap = GapAnalysis(**data)
    assert len(gap.missingSkills) == 1
    assert gap.missingSkills[0] == "Kubernetes"
