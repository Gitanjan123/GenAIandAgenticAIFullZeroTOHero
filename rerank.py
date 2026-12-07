import json
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client()


def rerank(question: str, chunks: list[str], keep: int = 3) -> list[str]:
    numbered = "\n\n".join(f"[{i}] {c[:600]}" for i, c in enumerate(chunks))
    prompt = f"""Score each passage from 0 to 10 for how well it helps answer the question.
Return only a JSON list of integers, one score per passage, in order.

Question: {question}

Passages:
{numbered}"""
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
        config=types.GenerateContentConfig(
            temperature=0,
            response_mime_type="application/json",
        ),
    )
    scores = json.loads(response.text)
    ranked = sorted(zip(scores, chunks), key=lambda x: x[0], reverse=True)
    return [c for _, c in ranked[:keep]]