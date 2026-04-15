from src.fetch_jobs import fetch_jobs
from src.preprocess import clean_job
from src.embeddings import embed_jobs
from src.vector_store import build_index
import os
import json
import numpy as np
import faiss


def build_dataset():
    os.makedirs("data", exist_ok=True)

    print("Fetching jobs...")
    raw_jobs = fetch_jobs(limit=100, max_pages=3)

    jobs = []
    for job in raw_jobs:
        cleaned = clean_job(job)
        if cleaned:
            jobs.append(cleaned)

    print(f"Clean jobs: {len(jobs)}")

    # Save jobs
    with open("data/jobs.json", "w", encoding="utf-8") as f:
        json.dump(jobs, f, indent=2, ensure_ascii=False)

    # Build embeddings
    print("Embedding jobs...")
    embeddings = embed_jobs(jobs)

    np.save("data/embeddings.npy", embeddings)

    # Build FAISS index
    index = build_index(embeddings)
    faiss.write_index(index, "data/index.faiss")

    print("Build complete ✔")


if __name__ == "__main__":
    build_dataset()