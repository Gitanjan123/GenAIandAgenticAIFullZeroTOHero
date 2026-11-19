import numpy as np
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client()

def embed(texts: list[str]) -> list[list[float]]:
    result = client.models.embed_content(
        model="gemini-embedding-001",
        contents=texts,
    )
    return [e.values for e in result.embeddings]

def cosine(a, b) -> float:
    a, b = np.array(a), np.array(b)
    return float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b)))

sentences = [
    "I want a refund for my order",
    "Please return my money",
    "The weather is sunny today",
]
vectors = embed(sentences)

print("Vector length:", len(vectors[0]))
print("refund vs return money:", round(cosine(vectors[0], vectors[1]), 3))
print("refund vs weather:     ", round(cosine(vectors[0], vectors[2]), 3))