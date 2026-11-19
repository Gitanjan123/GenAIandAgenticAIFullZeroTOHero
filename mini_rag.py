from dotenv import load_dotenv
from google import genai
from google.genai import types
from semantic_search import search

load_dotenv()
client = genai.Client()

question = "How long does a refund take?"
context = "\n".join(search(question, k=2))

prompt = f"""Answer the question using ONLY the context below.
If the answer is not in the context, say "I don't know."

<context>
{context}
</context>

Question: {question}"""

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=prompt,
    config=types.GenerateContentConfig(temperature=0),
)
print(response.text)