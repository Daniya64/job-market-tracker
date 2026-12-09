import pandas as pd
import requests
from io import BytesIO
import time

BASE = "https://raw.githubusercontent.com/Daniya64/job-market-tracker/main/data/export/"

for filename in ["jobs.csv", "job_skills.csv", "daily_snapshot.csv"]:

    print("\n" + "=" * 55)
    print(filename)
    print("=" * 55)

    local = pd.read_csv("data/export/" + filename)

    response = requests.get(
        BASE + filename,
        params={"check": time.time()},
        timeout=30
    )
    response.raise_for_status()
    github = pd.read_csv(BytesIO(response.content))

    print("Local rows:", len(local))
    print("GitHub rows:", len(github))

    if filename == "jobs.csv":
        local_active = local[
            local["is_active"].astype(str).str.lower().isin(["true", "1"])
        ]

        github_active = github[
            github["is_active"].astype(str).str.lower().isin(["true", "1"])
        ]

        print("\nLocal active jobs:", len(local_active))
        print("GitHub active jobs:", len(github_active))

        local_ids = set(local_active["job_id"].astype(str))
        github_ids = set(github_active["job_id"].astype(str))

        print("\nActive jobs only in LOCAL:")
        print(local_active[
            local_active["job_id"].astype(str).isin(local_ids - github_ids)
        ][["job_id", "title", "company", "city", "role_clean"]].to_string(index=False))

        print("\nActive jobs only in GITHUB:")
        print(github_active[
            github_active["job_id"].astype(str).isin(github_ids - local_ids)
        ][["job_id", "title", "company", "city", "role_clean"]].to_string(index=False))

        print("\nLocal salary records:", local["salary_avg_lpa"].notna().sum())
        print("GitHub salary records:", github["salary_avg_lpa"].notna().sum())

        print("\nLocal role counts:")
        print(local_active["role_clean"].value_counts())

        print("\nGitHub role counts:")
        print(github_active["role_clean"].value_counts())

    elif filename == "job_skills.csv":
        print("Local unique jobs:", local["job_id"].nunique())
        print("GitHub unique jobs:", github["job_id"].nunique())
        print("Local skills:", local["skill"].nunique())
        print("GitHub skills:", github["skill"].nunique())

    else:
        print("Local latest date:", local["snapshot_date"].max())
        print("GitHub latest date:", github["snapshot_date"].max())
        print("\nLocal latest records:")
        print(local.tail(8).to_string(index=False))
        print("\nGitHub latest records:")
        print(github.tail(8).to_string(index=False))

print("\nCOMPARISON COMPLETED")
