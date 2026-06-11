import os
import instructor
from groq import AsyncGroq
from schemas import ResumeProfile, JobDescriptionProfile, MatchScore

# Using instructor with Groq
client = instructor.from_groq(AsyncGroq(api_key=os.environ.get("GROQ_API_KEY")), mode=instructor.Mode.JSON)

async def score_resume(resume: ResumeProfile, jd: JobDescriptionProfile) -> MatchScore:
    """
    Evaluates the parsed resume against the parsed JD and returns structured scoring and gap analysis.
    """
    response = await client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": "You are an expert technical recruiter and ATS system. Evaluate the candidate's resume strictly against the provided job description. Provide an objective 0-100 score, explain why, and list missing skills and areas of weak evidence in the resume."},
            {"role": "user", "content": f"Resume Data:\n{resume.model_dump_json(indent=2)}\n\nJob Description Data:\n{jd.model_dump_json(indent=2)}"}
        ],
        response_model=MatchScore,
        temperature=0.0
    )
    return response
