
import json
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client()

def rewrite_query(question: str) -> list[str]:

    prompt = f"""Rewrite the user's question as 3 different search queries for a document search.
Keep the meaning. Use clear, specific wording and likely keywords.
Return only a JSON list of 3 strings.

Question: {question}"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
        config=types.GenerateContentConfig(
            temperature=0.3,
            response_mime_type="application/json"
        ),
    )

    return json.loads(response.text)

if __name__ == "__main__":
    print(rewrite_query("refund time?"))
