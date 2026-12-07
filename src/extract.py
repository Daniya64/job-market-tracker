
import os
import json
import time
import datetime
import requests
from dotenv import load_dotenv

load_dotenv()

APP_ID = os.getenv("ADZUNA_ID")
APP_KEY = os.getenv("ADZUNA_KEY")


# Main job search terms
ROLES = [
    "data analyst",
    "business analyst",
    "data scientist",
    "power bi developer"
]


# Additional fresher-focused search terms
FRESHER_ROLES = [
    "junior data analyst",
    "data analyst fresher",
    "entry level data analyst",
    "associate analyst",
    "trainee analyst"
]


# Combine all search terms
SEARCH_TERMS = ROLES + FRESHER_ROLES


PAGES_PER_ROLE = 3
RESULTS_PER_PAGE = 50

BASE_URL = "https://api.adzuna.com/v1/api/jobs/in/search/{page}"


def fetch_page(role, page, retries=3):

    params = {
        "app_id": APP_ID,
        "app_key": APP_KEY,
        "what": role,
        "title_only": role,
        "results_per_page": RESULTS_PER_PAGE,
        "sort_by": "date",
        "max_days_old": 30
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

            print(
                f"[{role} p{page}] "
                f"attempt {attempt} failed: {e}"
            )

            time.sleep(2 * attempt)

    return []


def main():

    fetched_at = datetime.datetime.now(
        datetime.timezone.utc
    ).isoformat()

    all_jobs = []
    seen_ids = set()

    for role in SEARCH_TERMS:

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

                job["salary_is_predicted"] = job.get(
                    "salary_is_predicted"
                )

                all_jobs.append(job)

            time.sleep(1)

        print(
            f"{role}: total unique jobs so far "
            f"{len(all_jobs)}"
        )

    os.makedirs("data/raw", exist_ok=True)

    path = (
        f"data/raw/jobs_{datetime.date.today()}.json"
    )

    with open(path, "w", encoding="utf-8") as f:

        json.dump(
            all_jobs,
            f,
            indent=2,
            ensure_ascii=False
        )

    print("\n========== EXTRACTION REPORT ==========")

    print("Search terms:", len(SEARCH_TERMS))
    print("Unique jobs collected:", len(all_jobs))

    print(f"Saved jobs to {path}")


if __name__ == "__main__":
    main()
