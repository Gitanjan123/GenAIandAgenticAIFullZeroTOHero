import json
from dotenv import load_dotenv
from google import genai
from google.genai import types
from pydantic import BaseModel

load_dotenv()
client = genai.Client()

class Invoice(BaseModel):
    vendor: str
    invoice_number: str | None
    date: str | None
    total_amount: float | None
    currency: str | None

text = """
Hi team, please find the bill from Sharma Electricals.
Invoice no: INV-2026-0457, dated 12 Nov 2026.
Items: 2 monitors, 1 keyboard. Total payable is Rs. 48,500.
"""

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=f"Extract the invoice details. Use null if a value is missing. Do not guess.\n\n{text}",
    config=types.GenerateContentConfig(
        temperature=0,
        response_mime_type="application/json",
        response_schema=Invoice,
    ),
)

data = json.loads(response.text)   # string -> dict
print(data)
print("Vendor:", data["vendor"])
print("Total:", data["total_amount"])

# Typed object (like a Java POJO)
invoice = Invoice(**data)
print(invoice)