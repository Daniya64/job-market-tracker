
import sqlite3
import os
import pandas as pd


def main():

    os.makedirs("data/export", exist_ok=True)

    con = sqlite3.connect("data/jobs.db")

    jobs = pd.read_sql("SELECT * FROM jobs", con)

    latest = jobs["last_seen_date"].max()

    jobs["is_active"] = jobs["last_seen_date"] == latest

    jobs["days_open"] = (
        pd.to_datetime(jobs["last_seen_date"]) -
        pd.to_datetime(jobs["first_seen_date"])
    ).dt.days

    jobs.to_csv("data/export/jobs.csv", index=False)

    pd.read_sql(
        "SELECT * FROM job_skills", con
    ).to_csv("data/export/job_skills.csv", index=False)

    pd.read_sql(
        "SELECT * FROM daily_snapshot", con
    ).to_csv("data/export/daily_snapshot.csv", index=False)

    con.close()

    print("CSV export completed successfully!")
    print("Latest date:", latest)


if __name__ == "__main__":
    main()
