from sentence_transformers import SentenceTransformer
import numpy as np


model = SentenceTransformer("all-MiniLM-L6-v2")

def get_embedding(text):
    "Embed text"
    return model.encode(text)



def embed_jobs(jobs):
    "Embed all jobs"
    texts = [job["description"] for job in jobs]

    embeddings = model.encode(texts, show_progress_bar=True)

    return np.array(embeddings)