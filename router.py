from llm import ask

SPECIALISTS = {
    "billing": "You are a billing support specialist. Be precise about amounts and refund timelines.",
    "technical": "You are a technical support engineer. Give numbered troubleshooting steps.",
    "general": "You are a friendly general support assistant. Keep answers short.",
}


def route(message: str) -> str:
    label = ask(
        "Classify the message into exactly one word: billing, technical, or general.\n"
        f"Message: {message}\nLabel:",
        temperature=0,
    ).lower()
    return label if label in SPECIALISTS else "general"    # safe fallback


def handle(message: str) -> str:
    category = route(message)
    print(f"[routed to: {category}]")
    return ask(message, system=SPECIALISTS[category])


if __name__ == "__main__":
    for m in ["I was charged twice", "The app crashes on login", "What are your office hours?"]:
        print(f"\nQ: {m}\nA: {handle(m)}")