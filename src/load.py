
import sqlite3
import datetime
import pandas as pd
from pathlib import Path

DB = "data/jobs.db"
today = str(datetime.date.today())


def main():
    jobs = pd.read_csv("data/clean_jobs.csv")
    skills = pd.read_csv("data/job_skills.csv")

    jobs["job_id"] = jobs["job_id"].astype(str)
    skills["job_id"] = skills["job_id"].astype(str)

    Path("data").mkdir(exist_ok=True)

    con = sqlite3.connect(DB)

    with open("sql/schema.sql", "r") as f:
        con.executescript(f.read())

    cur = con.cursor()

    cols = [
        "job_id", "title", "role_clean", "company", "city",
        "category", "experience_level", "salary_min_lpa",
        "salary_max_lpa", "salary_avg_lpa", "posted_date", "url"
    ]

    # Insert new jobs
    rows = jobs[cols].astype(object).where(
        jobs[cols].notna(), None
    ).values.tolist()

    cur.executemany(
        f"""
        INSERT OR IGNORE INTO jobs
        ({",".join(cols)}, first_seen_date, last_seen_date)
        VALUES ({",".join(["?"] * len(cols))}, ?, ?)
        """,
        [row + [today, today] for row in rows]
    )

    # Update last seen date for existing jobs
    cur.executemany(
        "UPDATE jobs SET last_seen_date = ? WHERE job_id = ?",
        [(today, j) for j in jobs["job_id"]]
    )

    # Insert extracted skills
    cur.executemany(
        """
        INSERT OR IGNORE INTO job_skills (job_id, skill)
        VALUES (?, ?)
        """,
        skills[["job_id", "skill"]].values.tolist()
    )

    # Save today's job market snapshot
    cur.execute(
        """
        INSERT OR REPLACE INTO daily_snapshot
        SELECT ?, role_clean, COUNT(*)
        FROM jobs
        WHERE last_seen_date = ?
        GROUP BY role_clean
        """,
        (today, today)
    )

    con.commit()

    print("Jobs in DB:", cur.execute(
        "SELECT COUNT(*) FROM jobs"
    ).fetchone()[0])

    print("Skills in DB:", cur.execute(
        "SELECT COUNT(*) FROM job_skills"
    ).fetchone()[0])

    print("Snapshots:", cur.execute(
        "SELECT COUNT(*) FROM daily_snapshot"
    ).fetchone()[0])

    con.close()


if __name__ == "__main__":
    main()
