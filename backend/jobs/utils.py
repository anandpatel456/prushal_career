import fitz
import json

from openai import OpenAI
from django.conf import settings


client = OpenAI(
    api_key=settings.OPENAI_API_KEY
)


def extract_pdf_text(pdf_path):

    text = ""

    doc = fitz.open(pdf_path)

    for page in doc:
        text += page.get_text()

    doc.close()

    return text


def screen_resume(
    resume_text,
    jd_text
):

    prompt = f"""
You are an ATS screening system.

Compare the candidate resume with the job description.

Return ONLY valid JSON.

Example:

{{
    "score": 85,
    "feedback": "Strong Python and Machine Learning skills."
}}

Resume:
{resume_text}

Job Description:
{jd_text}
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        temperature=0,
        messages=[
            {
                "role": "system",
                "content": "You are an ATS screening assistant."
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    content = response.choices[0].message.content

    return json.loads(content)

