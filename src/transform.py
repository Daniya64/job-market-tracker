
import pandas as pd
import json
import glob
import re
import os


# Load latest raw job data
def load_latest_raw():
    files = sorted(glob.glob("data/raw/jobs_*.json"))

    if not files:
        raise FileNotFoundError("No raw job files found in data/raw/")

    file = files[-1]

    with open(file, encoding="utf-8") as f:
        data = json.load(f)

    return pd.json_normalize(data)


# Standardize city names

def standardize_city(location):

    if pd.isna(location) or not str(location).strip():
        return "Not specified"

    city = str(location).split(",")[0].strip()

    if city.lower() in ["india", "remote"]:
        return "Not specified"

    city_mapping = {
        "Bangalore": "Bengaluru",
        "Bengaluru": "Bengaluru",
        "Bombay": "Mumbai",
        "Mumbai": "Mumbai",
        "Madras": "Chennai",
        "Chennai": "Chennai",
        "Gurgaon": "Gurugram",
        "Gurugram": "Gurugram",
        "Calcutta": "Kolkata",
        "Kolkata": "Kolkata"
    }

    return city_mapping.get(city, city)


# Standardize job titles
def standardize_title(title):

    t = str(title).lower()

    if "data analyst" in t:
        return "Data Analyst"

    if "business analyst" in t:
        return "Business Analyst"

    if "data scientist" in t:
        return "Data Scientist"

    if "data engineer" in t:
        return "Data Engineer"

    if "power bi" in t or "bi developer" in t:
        return "BI Developer"

    return "Other"


# Identify experience level
def experience_level(title):

    t = str(title).lower()

    if any(k in t for k in [
        "intern", "trainee", "fresher",
        "graduate", "junior", "entry"
    ]):
        return "Fresher/Junior"

    if any(k in t for k in [
        "senior", "sr.", "sr ", "lead",
        "manager", "head", "principal"
    ]):
        return "Senior"

    return "Not specified"


# Clean salary information
def add_salary(df):

    # Convert salary columns to numeric
    df["salary_min"] = pd.to_numeric(
        df["salary_min"], errors="coerce"
    )

    df["salary_max"] = pd.to_numeric(
        df["salary_max"], errors="coerce"
    )

    # Convert annual INR assumption to LPA
    df["salary_min_lpa"] = df["salary_min"] / 100000
    df["salary_max_lpa"] = df["salary_max"] / 100000

    df["salary_avg_lpa"] = df[
        ["salary_min_lpa", "salary_max_lpa"]
    ].mean(axis=1)

    # Identify salary availability
    df["has_salary"] = df["salary_avg_lpa"].notna()

    # Identify unrealistic salaries
    df["salary_outlier"] = (
        (df["salary_avg_lpa"] < 1) |
        (df["salary_avg_lpa"] > 80)
    )

    # Remove outlier values from LPA analysis,
    # but preserve original salary_min and salary_max
    df.loc[
        df["salary_outlier"],
        [
            "salary_min_lpa",
            "salary_max_lpa",
            "salary_avg_lpa"
        ]
    ] = None

    return df


# Group cities with fewer than 5 jobs into Other
def group_small_cities(df):

    city_counts = df["city"].value_counts()

    small_cities = city_counts[
        city_counts < 5
    ].index

    df.loc[
        df["city"].isin(small_cities),
        "city"
    ] = "Other"

    return df


# Main cleaning function
def clean(df):

    original_rows = len(df)

    df = df.rename(columns={
        "id": "job_id",
        "company.display_name": "company",
        "location.display_name": "location_raw",
        "category.label": "category",
        "redirect_url": "url",
        "created": "posted_date",
    })

    keep = [
        "job_id",
        "title",
        "company",
        "location_raw",
        "category",
        "salary_min",
        "salary_max",
        "salary_is_predicted",
        "posted_date",
        "description",
        "url",
        "search_role",
        "fetched_at"
    ]

    df = df[
        [c for c in keep if c in df.columns]
    ].copy()

    # Ensure salary columns exist
    for col in ["salary_min", "salary_max"]:
        if col not in df.columns:
            df[col] = None

    # Clean dates
    df["posted_date"] = pd.to_datetime(
        df["posted_date"],
        errors="coerce",
        utc=True
    ).dt.date

    df["job_id"] = df["job_id"].astype(str)

    # Remove duplicates
    before_duplicates = len(df)

    df = df.drop_duplicates(subset="job_id")

    df = df.drop_duplicates(
        subset=["title", "company", "location_raw"]
    )

    duplicates_removed = before_duplicates - len(df)

    # Clean text columns
    df["title"] = df["title"].fillna("").str.strip()

    df["company"] = (
        df["company"].fillna("Unknown").str.strip()
    )

    df["location_raw"] = (
        df["location_raw"].fillna("").str.strip()
    )

    # Standardize cities
    df["city"] = df["location_raw"].apply(
        standardize_city
    )

    df = group_small_cities(df)

    # Standardize roles
    df["role_clean"] = df["title"].apply(
        standardize_title
    )

    # Identify experience levels
    df["experience_level"] = df["title"].apply(
        experience_level
    )

    # Clean salary data
    df = add_salary(df)

    # Store quality information
    df.attrs["original_rows"] = original_rows
    df.attrs["duplicates_removed"] = duplicates_removed

    return df


def main():

    raw_df = load_latest_raw()

    df = clean(raw_df)

    print("\n========== CLEANED DATA PREVIEW ==========")
    print(df.head())

    print("\nDataset Shape:")
    print(df.shape)

    # Save cleaned data
    os.makedirs("data", exist_ok=True)

    df.to_csv("data/clean_jobs.csv", index=False)

    print("\nCleaned data saved successfully!")

    print("\n========== STANDARDIZED JOB ROLES ==========")
    print(df["role_clean"].value_counts())

    print("\n========== EXPERIENCE LEVEL ==========")
    print(df["experience_level"].value_counts())

    print("\n========== CITY DISTRIBUTION ==========")
    print(df["city"].value_counts())

    print("\n========== SALARY SUMMARY ==========")

    print("Jobs with salary:", df["has_salary"].sum())

    print(
        "Salary availability:",
        round(df["has_salary"].mean() * 100, 2),
        "%"
    )

    print("Salary outliers:", df["salary_outlier"].sum())

    print(
        df[
            [
                "salary_min_lpa",
                "salary_max_lpa",
                "salary_avg_lpa"
            ]
        ].describe()
    )

    print("\n========== DATA QUALITY REPORT ==========")

    print("Total raw rows:", df.attrs["original_rows"])
    print("Total cleaned rows:", len(df))

    print(
        "Duplicates removed:",
        df.attrs["duplicates_removed"]
    )

    print(
        "Missing salary:",
        round(df["salary_avg_lpa"].isna().mean() * 100, 2),
        "%"
    )

    print(
        "Other roles:",
        round((df["role_clean"] == "Other").mean() * 100, 2),
        "%"
    )

    print(
        "Not specified experience:",
        round(
            (df["experience_level"] == "Not specified").mean() * 100,
            2
        ),
        "%"
    )

    print("\nCleaning pipeline completed successfully!")


if __name__ == "__main__":
    main()
