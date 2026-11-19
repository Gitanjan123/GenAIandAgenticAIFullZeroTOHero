from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client()

def ask(prompt: str, temperature: float = 0.2) -> str:
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
        config=types.GenerateContentConfig(temperature=temperature),
    )
    return response.text.strip()

review = "The delivery was late and the box was damaged, but support fixed it quickly."

# Vague prompt
print("VAGUE:\n", ask(f"What do you think of this? {review}"))

# Clear prompt
print("\nCLEAR:\n", ask(
    f"Classify the sentiment of this review as exactly one word: "
    f"Positive, Negative, or Mixed.\n\nReview: {review}"
))