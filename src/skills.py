
import pandas as pd
import re
from pathlib import Path


# Technical and data-related skills
SKILLS = [
    "Python",
    "SQL",
    "Excel",
    "Advanced Excel",
    "Power BI",
    "Tableau",
    "Looker",
    "Qlik",
    "Java",
    "JavaScript",
    "C++",
    "C#",
    "PostgreSQL",
    "MySQL",
    "MongoDB",
    "AWS",
    "Azure",
    "Google Cloud",
    "ETL",
    "Data Warehousing",
    "Business Intelligence",
    "Statistics",
    "Machine Learning",
    "Deep Learning",
    "Pandas",
    "NumPy",
    "TensorFlow",
    "PyTorch",
    "Scikit-learn",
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


def extract_skills(title, description):

    if pd.isna(title):
        title = ""

    if pd.isna(description):
        description = ""

    # Combine job title and description
    text = f"{title} {description}".lower()

    found_skills = []

    for skill in SKILLS:

        pattern = r"(?<!\w)" + re.escape(skill.lower()) + r"(?!\w)"

        if re.search(pattern, text):

            found_skills.append(skill)

    return found_skills


def main():

    input_file = Path("data/clean_jobs.csv")
    output_file = Path("data/job_skills.csv")

    # Check input file
    if not input_file.exists():
        raise FileNotFoundError(
            f"Input file not found: {input_file}"
        )

    # Read cleaned job data
    df = pd.read_csv(input_file)

    print("Total jobs:", len(df))

    # Extract skills from title and description
    df["skills_extracted"] = df.apply(
        lambda row: extract_skills(
            row.get("title", ""),
            row.get("description", "")
        ),
        axis=1
    )

    # Create job-skill records
    records = []

    for index, row in df.iterrows():

        for skill in row["skills_extracted"]:

            records.append({
                "job_id": row["job_id"] if "job_id" in df.columns else index,
                "title": row["title"],
                "company": row["company"],
                "role": row["role_clean"] if "role_clean" in df.columns else "Unknown",
                "skill": skill
            })

    skills_df = pd.DataFrame(
        records,
        columns=[
            "job_id",
            "title",
            "company",
            "role",
            "skill"
        ]
    )

    # Remove duplicate job-skill combinations
    skills_df = skills_df.drop_duplicates(
        subset=["job_id", "skill"]
    )

    # Save output
    output_file.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    skills_df.to_csv(
        output_file,
        index=False
    )

    print("\n========== SKILL EXTRACTION REPORT ==========")

    print("Total jobs processed:", len(df))
    print("Total job-skill records:", len(skills_df))
    print("Unique skills found:", skills_df["skill"].nunique())

    print("\nJobs with detected skills:")

    print(
        skills_df["job_id"].nunique()
    )

    print("\nTop 15 Skills:")

    if not skills_df.empty:

        print(
            skills_df["skill"]
            .value_counts()
            .head(15)
            .to_string()
        )

    else:
        print("No skills detected.")

    print("\nSaved successfully:", output_file)


if __name__ == "__main__":
    main()
