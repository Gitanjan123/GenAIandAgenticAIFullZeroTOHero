import os
import chromadb
from pypdf import PdfReader
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client()

EMBED_MODEL = "gemini-embedding-001"
CHAT_MODEL = "gemini-2.5-flash"
CHUNK_SIZE = 800      # characters per chunk
OVERLAP = 150         # characters shared between neighbouring chunks
TOP_K = 4
MAX_DISTANCE = 0.6    # cosine distance cutoff (lower = more similar); tune it

chroma = chromadb.PersistentClient(path="chroma_db")   # saved on disk
collection = chroma.get_or_create_collection(
    name="pdf_docs",
    metadata={"hnsw:space": "cosine"},   # use cosine distance
)


# ---------- 1. Load ----------
def load_pdf(path: str) -> list[tuple[int, str]]:
    reader = PdfReader(path)
    pages = []
    for i, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""
        if text.strip():
            pages.append((i, text))
    return pages


# ---------- 2. Chunk ----------
def chunk_text(text: str, size: int = CHUNK_SIZE, overlap: int = OVERLAP) -> list[str]:
    chunks = []
    start = 0
    while start < len(text):
        chunks.append(text[start:start + size])
        start += size - overlap
    return chunks


# ---------- 3. Embed ----------
def embed(texts: list[str]) -> list[list[float]]:
    vectors = []
    for i in range(0, len(texts), 50):            # send in batches of 50
        batch = texts[i:i + 50]
        result = client.models.embed_content(model=EMBED_MODEL, contents=batch)
        vectors.extend(e.values for e in result.embeddings)
    return vectors


# ---------- 4. Store ----------
def ingest(path: str) -> None:
    filename = os.path.basename(path)
    ids, docs, metas = [], [], []
    for page_num, text in load_pdf(path):
        for j, chunk in enumerate(chunk_text(text)):
            ids.append(f"{filename}-p{page_num}-c{j}")
            docs.append(chunk)
            metas.append({"source": filename, "page": page_num})

    if not docs:
        print("No text found. Is this a scanned PDF?")
        return

    collection.upsert(ids=ids, documents=docs, metadatas=metas, embeddings=embed(docs))
    print(f"Stored {len(docs)} chunks from {filename}")


# ---------- 5-6. Retrieve ----------
def retrieve(question: str):
    results = collection.query(
        query_embeddings=embed([question]),
        n_results=TOP_K,
    )
    hits = []
    for doc, meta, dist in zip(
        results["documents"][0], results["metadatas"][0], results["distances"][0]
    ):
        if dist <= MAX_DISTANCE:                  # drop irrelevant chunks
            hits.append((doc, meta, dist))
    return hits


# ---------- 7-8. Augment + Generate ----------
def answer(question: str) -> str:
    hits = retrieve(question)
    if not hits:
        return "I couldn't find relevant information in the document."

    context = "\n\n".join(
        f"[Source: {m['source']}, page {m['page']}]\n{doc}" for doc, m, _ in hits
    )
    prompt = f"""You are a helpful assistant. Answer the question using ONLY the context below.
If the answer is not in the context, say "I don't know based on the document."
Mention the page number(s) you used.

<context>
{context}
</context>

Question: {question}"""

    response = client.models.generate_content(
        model=CHAT_MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(temperature=0),
    )
    pages = sorted({m["page"] for _, m, _ in hits})
    return f"{response.text.strip()}\n\n(Pages retrieved: {pages})"


if __name__ == "__main__":
    path = input("PDF path (e.g. sample.pdf): ").strip().strip('"')
    ingest(path)
    print("Ask questions about the PDF. Type 'quit' to stop.\n")
    while True:
        q = input("You: ")
        if q.lower() in ("quit", "exit"):
            break
        print("\nBot:", answer(q), "\n")