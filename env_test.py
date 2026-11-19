from dotenv import load_dotenv
from google import genai

load_dotenv()              # loads variables from .env
client = genai.Client()    # reads GEMINI_API_KEY automatically

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="Say hello in one sentence."
)
print(response.text)