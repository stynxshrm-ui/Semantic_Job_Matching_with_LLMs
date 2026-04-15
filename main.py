from src.fetch_jobs import fetch_jobs
from src.preprocess import clean_job
import json
import os

DATA_PATH = "data/jobs.json"

def main():
    raw_jobs = fetch_jobs(limit=100, max_pages=3)

    cleaned_jobs = []

    for job in raw_jobs:
        cleaned = clean_job(job)
        if cleaned:
            cleaned_jobs.append(cleaned)

    print(f"Raw jobs: {len(raw_jobs)}")
    print(f"Clean jobs: {len(cleaned_jobs)}")

    os.makedirs("data", exist_ok=True)
    with open("data/jobs.json", "w", encoding="utf-8") as f:
        json.dump(cleaned_jobs, f, indent=2, ensure_ascii=False)


if __name__ == "__main__":
    main()