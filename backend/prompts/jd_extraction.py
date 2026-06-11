import os
import instructor
from groq import AsyncGroq
from schemas import JobDescriptionProfile

# Using instructor with Groq
client = instructor.from_groq(AsyncGroq(api_key=os.environ.get("GROQ_API_KEY")), mode=instructor.Mode.JSON)

async def extract_jd(jd_text: str) -> JobDescriptionProfile:
    """
    Extracts structured data from a raw job description string.
    """
    response = await client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": "You are an expert HR assistant. Extract the requested job description details into structured JSON. Deduplicate skills, normalize seniority (e.g., 'Entry', 'Junior', 'Mid', 'Senior', 'Lead', 'Director'), and strip empty arrays."},
            {"role": "user", "content": f"Extract details from this job description:\n\n{jd_text}"}
        ],
        response_model=JobDescriptionProfile,
        temperature=0.0
    )
    return response
