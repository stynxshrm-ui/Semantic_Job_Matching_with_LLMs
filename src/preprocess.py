# src/preprocess.py

def clean_job(job):
    description = job.get("description", {}).get("text", "")

    if not description or len(description.strip()) < 50:
        return None

    return {
        "id": job.get("id"),
        "title": job.get("headline", "").strip(),
        "description": description.strip(),
        "employer": (job.get("employer") or {}).get("name"),
        "location": (job.get("workplace_address") or {}).get("municipality"),
        "published": job.get("publication_date")
    }