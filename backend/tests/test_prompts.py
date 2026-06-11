import pytest
from unittest.mock import patch, AsyncMock
from backend.schemas import ResumeProfile

@pytest.mark.asyncio
async def test_parse_resume_clean_mock():
    """
    Stub test to verify the logic around LLM interactions.
    This replaces the actual LLM call with a mock to ensure our application logic handles the structured output correctly.
    """
    # Import inside to avoid loading env vars or triggering init code if any
    from backend.prompts.resume_parser import parse_resume_clean
    
    mock_response = ResumeProfile(
        contact={"name": "Mock User", "email": "mock@example.com", "phone": "1234567890"},
        summary="Mocked summary",
        skills=["Testing", "Mocking"],
        experience=[],
        projects=[],
        education=[],
        certifications=[]
    )
    
    with patch("backend.prompts.resume_parser.client.chat.completions.create", new_callable=AsyncMock) as mock_create:
        # Mocking the parsed structure returned by Instructor
        mock_create.return_value = mock_response
        
        result = await parse_resume_clean("Raw text resume content")
        
        assert result.contact["name"] == "Mock User"
        assert "Testing" in result.skills
        mock_create.assert_called_once()
