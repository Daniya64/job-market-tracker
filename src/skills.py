
import pandas as pd
import re
from pathlib import Path


# Skills to identify in job descriptions
SKILLS = [
    "Python",
    "SQL",
    "Excel",
    "Power BI",
    "Tableau",
    "Java",
    "JavaScript",
    "C++",
    "C#",
    "HTML",
    "CSS",
    "React",
    "Node.js",
    "AWS",
    "Azure",
    "Google Cloud",
    "Machine Learning",
    "Deep Learning",
    "Data Analysis",
    "Data Visualization",
    "Statistics",
    "Pandas",
    "NumPy",
    "TensorFlow",
    "PyTorch",
    "Scikit-learn",
    "PostgreSQL",
    "MySQL",
    "MongoDB",
    "Spark",
    "Hadoop",
    "Git",
    "Docker",
    "Kubernetes",
    "Linux",
    "ETL",
    "Data Engineering",
    "PowerPoint",
    "Communication"
]


def extract_skills(description):

    if pd.isna(description):
        return []

    description = str(description)

    found_skills = []

    for skill in SKILLS:

        pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

        if re.search(pattern, description, re.IGNORECASE):
            found_skills.append(skill)

    return found_skills


def main():

    input_file = Path("data/clean_jobs.csv")
    output_file = Path("data/job_skills.csv")

    # Read cleaned job data
    df = pd.read_csv(input_file)

    print("Total jobs:", len(df))

    # Extract skills from descriptions
    df["skills_extracted"] = df["description"].apply(extract_skills)

    # Create long-format job-skill records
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

    # Convert records into DataFrame
    skills_df = pd.DataFrame(
        records,
        columns=["job_id", "title", "company", "role", "skill"]
    )

    # Save output
    skills_df.to_csv(output_file, index=False)

    print("\n========== SKILL EXTRACTION REPORT ==========")

    print("Total jobs processed:", len(df))
    print("Total job-skill records:", len(skills_df))
    print("Unique skills found:", skills_df["skill"].nunique())

    print("\nTop 10 Skills:")

    print(
        skills_df["skill"]
        .value_counts()
        .head(10)
        .to_string()
    )

    print("\nSaved successfully:", output_file)


if __name__ == "__main__":
    main()
