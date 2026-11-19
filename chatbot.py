from google import genai

client = genai.Client()
history = []   # our app stores the conversation

while True:
    user_input = input("You: ")
    if user_input.lower() in ("quit", "exit"):
        break

    history.append({"role": "user", "parts": [{"text": user_input}]})

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=history   # sending ALL previous messages
    )

    reply = response.text
    print("Bot:", reply)
    history.append({"role": "model", "parts": [{"text": reply}]})