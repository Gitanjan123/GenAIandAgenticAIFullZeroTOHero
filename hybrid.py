from rank_bm25 import BM25Okapi
from pdf_rag import collection, embed

data = collection.get()                  # all stored chunks
ids, docs, metas = data["ids"], data["documents"], data["metadatas"]
bm25 = BM25Okapi([d.lower().split() for d in docs])


def vector_search(q: str, k: int = 10) -> list[str]:
    res = collection.query(query_embeddings=embed([q]), n_results=k)
    return res["ids"][0]


def keyword_search(q: str, k: int = 10) -> list[str]:
    scores = bm25.get_scores(q.lower().split())
    top = sorted(range(len(docs)), key=lambda i: scores[i], reverse=True)[:k]
    return [ids[i] for i in top]


def rrf(rank_lists: list[list[str]], c: int = 60) -> list[str]:
    scores: dict[str, float] = {}
    for lst in rank_lists:
        for rank, id_ in enumerate(lst, start=1):
            scores[id_] = scores.get(id_, 0) + 1 / (c + rank)
    return sorted(scores, key=scores.get, reverse=True)


def hybrid_search(q: str, k: int = 4):
    merged = rrf([vector_search(q), keyword_search(q)])[:k]
    lookup = {id_: (docs[i], metas[i]) for i, id_ in enumerate(ids)}
    return [lookup[m] for m in merged]


if __name__ == "__main__":
    q = input("Query (try an exact term from your PDF): ")
    for doc, meta in hybrid_search(q):
        print(f"[page {meta['page']}] {doc[:150]}...\n")