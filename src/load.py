
import sqlite3
import datetime
import pandas as pd
from pathlib import Path

DB = "data/jobs.db"
today = str(datetime.date.today())


def main():

    jobs = pd.read_csv("data/clean_jobs.csv", dtype={"job_id": str})
    skills = pd.read_csv("data/job_skills.csv", dtype={"job_id": str})
    processed = pd.read_csv(
        "data/skill_reprocessed_ids.csv",
        dtype={"job_id": str}
    )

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

    # Update last seen date for current jobs
    cur.executemany(
        "UPDATE jobs SET last_seen_date = ? WHERE job_id = ?",
        [(today, j) for j in jobs["job_id"]]
    )

    # Replace skills only for jobs whose descriptions were reprocessed
    processed_ids = processed["job_id"].dropna().astype(str).tolist()

    cur.executemany(
        "DELETE FROM job_skills WHERE job_id = ?",
        [(job_id,) for job_id in processed_ids]
    )

    # Insert newly extracted skills
    if not skills.empty:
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

    print("Jobs with skill records:", cur.execute(
        "SELECT COUNT(DISTINCT job_id) FROM job_skills"
    ).fetchone()[0])

    print("Reprocessed jobs:", len(processed_ids))

    print("Snapshots:", cur.execute(
        "SELECT COUNT(*) FROM daily_snapshot"
    ).fetchone()[0])

    con.close()


if __name__ == "__main__":
    main()
