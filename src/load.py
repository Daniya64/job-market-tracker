
import sqlite3
import datetime
import pandas as pd
from pathlib import Path


DB = "data/jobs.db"
today = str(datetime.date.today())


def main():

    # Read cleaned jobs and extracted skills
    jobs = pd.read_csv(
        "data/clean_jobs.csv",
        dtype={"job_id": str}
    )

    skills = pd.read_csv(
        "data/job_skills.csv",
        dtype={"job_id": str}
    )

    Path("data").mkdir(exist_ok=True)

    # Connect to database
    con = sqlite3.connect(DB)

    with open("sql/schema.sql", "r") as f:
        con.executescript(f.read())

    cur = con.cursor()

    cols = [
        "job_id",
        "title",
        "role_clean",
        "company",
        "city",
        "category",
        "experience_level",
        "salary_min_lpa",
        "salary_max_lpa",
        "salary_avg_lpa",
        "posted_date",
        "url"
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

    # Update last seen date for current jobs
    cur.executemany(
        "UPDATE jobs SET last_seen_date = ? WHERE job_id = ?",
        [(today, job_id) for job_id in jobs["job_id"]]
    )

    # Insert extracted job skills
    if not skills.empty:

        cur.executemany(
            """
            INSERT OR IGNORE INTO job_skills (job_id, skill)
            VALUES (?, ?)
            """,
            skills[["job_id", "skill"]].astype(str).values.tolist()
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

    print("\n========== DATABASE REPORT ==========")

    print(
        "Jobs in DB:",
        cur.execute("SELECT COUNT(*) FROM jobs").fetchone()[0]
    )

    print(
        "Skills in DB:",
        cur.execute("SELECT COUNT(*) FROM job_skills").fetchone()[0]
    )

    print(
        "Jobs with skill records:",
        cur.execute(
            "SELECT COUNT(DISTINCT job_id) FROM job_skills"
        ).fetchone()[0]
    )

    print(
        "Snapshots:",
        cur.execute("SELECT COUNT(*) FROM daily_snapshot").fetchone()[0]
    )

    con.close()

    print("\nDatabase loading completed successfully.")


if __name__ == "__main__":
    main()
