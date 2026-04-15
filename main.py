import json
import numpy as np
import faiss
from src.embeddings import get_embedding
from src.vector_store import search


def load_data():
    jobs = json.load(open("data/jobs.json", "r", encoding="utf-8"))
    embeddings = np.load("data/embeddings.npy")
    index = faiss.read_index("data/index.faiss")
    return jobs, embeddings, index


def main():
    jobs, embeddings, index = load_data()

    query = "python machine learning job in stockholm"
    query_emb = get_embedding(query)

    results = search(index, query_emb, jobs, k=5)

    print("\nTop matches:\n")
    for r in results:
        print("-", r["title"], "|", r["employer"])


if __name__ == "__main__":
    main()