
import pandas as pd
import re
import json
import glob
import sqlite3
from pathlib import Path


SKILLS = [
    "Advanced Excel",
    "Power BI",
    "Business Intelligence",
    "PostgreSQL",
    "JavaScript",
    "Scikit-learn",
    "Google Cloud",
    "Data Warehousing",
    "Python",
    "SQL",
    "Excel",
    "Tableau",
    "Looker",
    "Qlik",
    "Java",
    "C++",
    "C#",
    "MySQL",
    "MongoDB",
    "AWS",
    "Azure",
    "ETL",
    "Statistics",
    "Pandas",
    "NumPy",
    "TensorFlow",
    "PyTorch",
    "Spark",
    "Hadoop",
    "Git",
    "Docker",
    "Kubernetes",
    "Linux",
    "HTML",
    "React",
    "Node.js"
]


def extract_skills(description):

    if pd.isna(description):
        description = ""

    text = str(description).lower()
    found = []

    for skill in SKILLS:
        pattern = r"(?<!\w)" + re.escape(skill.lower()) + r"(?!\w)"

        if re.search(pattern, text):
            if skill == "Excel" and "Advanced Excel" in found:
                continue

            found.append(skill)

    return found


def main():

    raw_files = sorted(glob.glob("data/raw/jobs_*.json"))

    if not raw_files:
        raise FileNotFoundError("No raw JSON files found.")

    print("Raw files found:", len(raw_files))

    frames = []

    for file in raw_files:
        with open(file, encoding="utf-8") as f:
            data = json.load(f)

        frame = pd.json_normalize(data)
        frames.append(frame)

    raw = pd.concat(frames, ignore_index=True)

    raw = raw.rename(columns={"id": "job_id"})
    raw["job_id"] = raw["job_id"].astype(str)

    raw = raw.drop_duplicates(
        subset="job_id",
        keep="last"
    )

    # Read existing database job IDs and role information
    con = sqlite3.connect("data/jobs.db")

    db_jobs = pd.read_sql(
        "SELECT job_id, role_clean FROM jobs",
        con
    )

    con.close()

    db_jobs["job_id"] = db_jobs["job_id"].astype(str)

    eligible_ids = set(db_jobs["job_id"])

    role_map = dict(
        zip(db_jobs["job_id"], db_jobs["role_clean"])
    )

    # Include current cleaned jobs, including newly fetched jobs
    clean_file = Path("data/clean_jobs.csv")

    if clean_file.exists():
        clean = pd.read_csv(clean_file, dtype={"job_id": str})

        eligible_ids.update(clean["job_id"].dropna())

        if "role_clean" in clean.columns:
            role_map.update(
                dict(zip(clean["job_id"], clean["role_clean"]))
            )

    # Only process raw jobs that belong to the database
    # or the current cleaned dataset
    raw = raw[raw["job_id"].isin(eligible_ids)].copy()

    print("Unique raw jobs:", len(raw))

    print("Eligible jobs with descriptions:", len(raw))

    records = []

    for _, row in raw.iterrows():

        description = row.get("description", "")
        detected = extract_skills(description)

        for skill in detected:
            records.append({
                "job_id": row["job_id"],
                "title": row.get("title", ""),
                "company": row.get("company.display_name", "Unknown"),
                "role": role_map.get(row["job_id"], "Unknown"),
                "skill": skill
            })

    skills_df = pd.DataFrame(
        records,
        columns=["job_id", "title", "company", "role", "skill"]
    )

    skills_df = skills_df.drop_duplicates(
        subset=["job_id", "skill"]
    )

    Path("data").mkdir(exist_ok=True)

    skills_df.to_csv("data/job_skills.csv", index=False)

    # Save IDs separately, including jobs where no skills were detected.
    processed = pd.DataFrame({
        "job_id": raw["job_id"].drop_duplicates()
    })

    processed.to_csv(
        "data/skill_reprocessed_ids.csv",
        index=False
    )

    print("\n========== SKILL EXTRACTION REPORT ==========")
    print("Jobs reprocessed:", len(processed))
    print("Jobs with detected skills:", skills_df["job_id"].nunique())
    print("Skill records generated:", len(skills_df))
    print("Unique skills:", skills_df["skill"].nunique())

    if not skills_df.empty:
        print("\nTop 15 skills:")
        print(skills_df["skill"].value_counts().head(15).to_string())

    print("\nSaved: data/job_skills.csv")
    print("Saved: data/skill_reprocessed_ids.csv")


if __name__ == "__main__":
    main()
