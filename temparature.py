from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client()

prompt = "Give me a name for a coffee shop. Only the name."

for temp in [0.0, 1.5]:
    print(f"\n--- temperature = {temp} ---")
    for i in range(3):
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
            config=types.GenerateContentConfig(temperature=temp)
        )
        print(response.text.strip())