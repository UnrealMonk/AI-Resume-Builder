import os
import instructor
from groq import AsyncGroq
from schemas import ResumeProfile

# Using instructor with Groq
client = instructor.from_groq(AsyncGroq(api_key=os.environ.get("GROQ_API_KEY")), mode=instructor.Mode.JSON)

async def parse_resume_clean(resume_text: str) -> ResumeProfile:
    """
    Cleans and structures a raw resume string into a ResumeProfile.
    """
    response = await client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": "You are an expert ATS resume parser. Extract the resume text into the exact requested JSON structure. Do not invent or hallucinate any information. If a section is missing, return an empty array or omit it as appropriate. Ensure bullets are distinct strings."},
            {"role": "user", "content": f"Parse this resume:\n\n{resume_text}"}
        ],
        response_model=ResumeProfile,
        temperature=0.0
    )
    return response
