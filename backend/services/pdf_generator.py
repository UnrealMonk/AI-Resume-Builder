import io
import os
from schemas import ResumeProfile
from jinja2 import Environment, FileSystemLoader
from playwright.async_api import async_playwright

async def generate_pdf(parsed_resume: ResumeProfile, tailored_resume: ResumeProfile) -> io.BytesIO:
    """
    Generates a PDF containing a side-by-side comparison of the original and tailored resumes.
    Uses Jinja2 for HTML templating and Playwright to render HTML to PDF.
    """
    
    # Setup Jinja2 environment
    templates_dir = os.path.join(os.path.dirname(__file__), "..", "templates")
    env = Environment(loader=FileSystemLoader(templates_dir))
    template = env.get_template("pdf_template.html")
    
    # Render HTML
    html_content = template.render(
        original=parsed_resume.model_dump(),
        tailored=tailored_resume.model_dump()
    )
    
    # Use Playwright to generate PDF asynchronously
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()
        
        await page.set_content(html_content, wait_until="networkidle")
        
        # We need a BytesIO object for streaming
        pdf_bytes = await page.pdf(
            format="A4",
            margin={"top": "10mm", "bottom": "10mm", "left": "10mm", "right": "10mm"},
            print_background=True
        )
        
        await browser.close()
        
        return io.BytesIO(pdf_bytes)
