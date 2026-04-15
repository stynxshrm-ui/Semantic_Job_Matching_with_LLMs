import requests
import json
import time

BASE_URL = "https://jobsearch.api.jobtechdev.se/search"


def fetch_jobs(limit=100, max_pages=5):
    all_jobs = []

    for page in range(max_pages):
        offset = page * limit

        params = {
            "limit": limit,
            "offset": offset
        }

        print(f"Fetching page {page + 1} (offset={offset})")

        response = requests.get(BASE_URL, params=params)

        if response.status_code != 200:
            print("Error:", response.status_code)
            break

        data = response.json()

        jobs = data.get("hits", [])

        if not jobs:
            print("No more jobs found.")
            break

        all_jobs.extend(jobs)

        time.sleep(0.5)  # be polite to API

    return all_jobs

def clean_job(job):
    return {
        "id": job.get("id"),
        "title": job.get("headline"),
        "description": job.get("description", {}).get("text", ""),
        "employer": job.get("employer", {}).get("name"),
        "location": job.get("workplace_address", {}).get("municipality"),
        "published": job.get("publication_date")
    }

def save_jobs(jobs, path="data/jobs.json"):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(jobs, f, ensure_ascii=False, indent=2)

