
import os
import json
import time
import datetime
import requests
from dotenv import load_dotenv

load_dotenv()

APP_ID = os.getenv("ADZUNA_ID")
APP_KEY = os.getenv("ADZUNA_KEY")

ROLES = [
    "data analyst",
    "business analyst",
    "data scientist",
    "power bi developer"
]

PAGES_PER_ROLE = 3
RESULTS_PER_PAGE = 50

BASE_URL = "https://api.adzuna.com/v1/api/jobs/in/search/{page}"


def fetch_page(role, page, retries=3):
    params = {
        "app_id": APP_ID,
        "app_key": APP_KEY,
        "what": role,
        "results_per_page": RESULTS_PER_PAGE,
        "sort_by": "date",
    }

    for attempt in range(1, retries + 1):
        try:
            r = requests.get(
                BASE_URL.format(page=page),
                params=params,
                timeout=30
            )

            r.raise_for_status()
            return r.json().get("results", [])

        except requests.exceptions.RequestException as e:
            print(f"[{role} p{page}] attempt {attempt} failed: {e}")
            time.sleep(2 * attempt)

    return []


def main():
    fetched_at = datetime.datetime.now(
        datetime.timezone.utc
    ).isoformat()

    all_jobs = []
    seen_ids = set()

    for role in ROLES:
        for page in range(1, PAGES_PER_ROLE + 1):

            jobs = fetch_page(role, page)

            if not jobs:
                break

            for job in jobs:
                job_id = job.get("id")

                if not job_id or job_id in seen_ids:
                    continue

                seen_ids.add(job_id)

                job["search_role"] = role
                job["fetched_at"] = fetched_at

                all_jobs.append(job)

            time.sleep(1)

        print(f"{role}: total so far {len(all_jobs)}")

    os.makedirs("data/raw", exist_ok=True)

    path = f"data/raw/jobs_{datetime.date.today()}.json"

    with open(path, "w", encoding="utf-8") as f:
        json.dump(all_jobs, f, indent=2, ensure_ascii=False)

    print(f"Saved {len(all_jobs)} jobs to {path}")


if __name__ == "__main__":
    main()
