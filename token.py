from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client()

text = "Large language models predict the next token."

count = client.models.count_tokens(model="gemini-2.5-flash", contents=text)
print("Tokens in prompt:", count.total_tokens)

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="Explain tokens in 2 sentences."
)
print(response.text)
print("Input tokens:", response.usage_metadata.prompt_token_count)
print("Output tokens:", response.usage_metadata.candidates_token_count)