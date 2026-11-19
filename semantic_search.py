import chromadb
from embeddings import embed   # note: this re-runs embeddings.py's prints, fine for now

chroma = chromadb.Client()                        # in-memory database
collection = chroma.create_collection("faq")

docs = [
    "You can reset your password from the login page using Forgot Password.",
    "Refunds are processed within 5 to 7 business days after approval.",
    "Our office is open Monday to Friday, 9 AM to 6 PM.",
    "To change your delivery address, contact support before the order ships.",
    "We accept credit cards, UPI and net banking.",
]

collection.add(
    ids=[f"doc{i}" for i in range(len(docs))],
    documents=docs,
    embeddings=embed(docs),
)

def search(query: str, k: int = 2):
    results = collection.query(query_embeddings=embed([query]), n_results=k)
    return results["documents"][0]

for q in ["How long to get my money back?", "I can't log in", "What payment options exist?"]:
    print(f"\nQ: {q}")
    for d in search(q):
        print("  ->", d)