import os
import instructor
from groq import AsyncGroq
from schemas import ResumeProfile, JobDescriptionProfile, GapAnalysis

# Using instructor with Groq
client = instructor.from_groq(AsyncGroq(api_key=os.environ.get("GROQ_API_KEY")), mode=instructor.Mode.JSON)

async def tailor_resume(resume: ResumeProfile, jd: JobDescriptionProfile, gaps: GapAnalysis) -> ResumeProfile:
    """
    Tailors the resume to the job description while maintaining truthfulness.
    """
    system_prompt = """
    You are an expert resume writer. Your task is to rewrite the provided resume to better match the job description.
    CRITICAL RULES:
    1. TRUTHFULNESS FIRST: Do NOT hallucinate, invent, or fabricate any jobs, skills, degrees, or metrics.
    2. Re-prioritize bullet points to highlight experiences relevant to the JD and Gap Analysis.
    3. Rephrase bullets using industry-standard action verbs aligned with the JD.
    4. Incorporate the missing skills organically into existing bullets ONLY IF there is implicit evidence that the candidate actually has that experience.
    5. You MUST output the exact JSON structure defined by the target ResumeProfile schema.
    """
    
    user_prompt = f"""
    Original Resume:
    {resume.model_dump_json(indent=2)}
    
    Job Description:
    {jd.model_dump_json(indent=2)}
    
    Gap Analysis & Recommendations:
    {gaps.model_dump_json(indent=2)}
    """
    
    response = await client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        response_model=ResumeProfile,
        temperature=0.2
    )
    return response
