
import json
from dotenv import load_dotenv
from google import genai
from google.genai import types
from pydantic import BaseModel

load_dotenv()
client = genai.Client()


# Define the expected resume structure
class Resume(BaseModel):
    name: str | None = None
    email: str | None = None
    skills: list[str] = []
    years_of_experience: float | None = None
    last_company: str | None = None


# Sample resume text
text = """
Name: Rahul Sharma
Email: rahul@gmail.com

Skills: Python, Java, React, SQL, FastAPI

Experience: 2 years

Last Company: ABC Technologies
"""


response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=f"""
    Extract the resume details.
    Use null if a value is missing.
    Do not guess or invent information.

    Resume:
    {text}
    """,
    config=types.GenerateContentConfig(
        temperature=0,
        response_mime_type="application/json",
        response_schema=Resume,
    ),
)

# Convert JSON string into dictionary
data = json.loads(response.text)

# Convert dictionary into Pydantic object
resume = Resume(**data)

print(resume)

print("\nName:", resume.name)
print("Email:", resume.email)
print("Experience:", resume.years_of_experience)
print("Last Company:", resume.last_company)

print("\nSkills:")
for skill in resume.skills:
    print(skill)
