from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client()

SYSTEM_PROMPT = (
    "You are a friendly Java mentor. Explain things simply, "
    "use short examples, and keep answers under 100 words."
)
MAX_MESSAGES = 10   # keep only the last 10 messages
history = []

while True:
    user_input = input("You: ")
    if user_input.lower() in ("quit", "exit"):
        break

    history.append({"role": "user", "parts": [{"text": user_input}]})
    history = history[-MAX_MESSAGES:]    # trim old messages

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=history,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT,
            temperature=0.3,
        ),
    )

    reply = response.text
    print("Bot:", reply)
    print(f"[tokens used: input={response.usage_metadata.prompt_token_count}, "
          f"output={response.usage_metadata.candidates_token_count}]")

    history.append({"role": "model", "parts": [{"text": reply}]})