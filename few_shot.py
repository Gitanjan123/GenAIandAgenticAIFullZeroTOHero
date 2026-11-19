from zero_shot import ask   # reuse the helper (this will also re-run zero_shot's prints; fine for now)

prompt = """Classify the support ticket into one category: Billing, Technical, or Account.

Ticket: "I was charged twice this month."
Category: Billing

Ticket: "The app crashes when I open settings."
Category: Technical

Ticket: "I forgot my password and can't log in."
Category: Account

Ticket: "My invoice shows the wrong amount."
Category:"""

print(ask(prompt, temperature=0))