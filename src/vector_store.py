import faiss
import numpy as np


def build_index(embeddings):
    dim = embeddings.shape[1]

    index = faiss.IndexFlatL2(dim)
    index.add(np.array(embeddings))

    return index

def search(index, query_embedding, jobs, k=5):
    "Search function"
    import numpy as np

    query_embedding = np.array([query_embedding])

    distances, indices = index.search(query_embedding, k)

    results = []

    for i in indices[0]:
        results.append(jobs[i])

    return results

