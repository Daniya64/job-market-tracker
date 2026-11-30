
import pandas as pd
import json
import glob
import re
import os


def load_latest_raw():
    file = sorted(glob.glob("data/raw/jobs_*.json"))[-1]

    with open(file, encoding="utf-8") as f:
        data = json.load(f)

    return pd.json_normalize(data)


def standardize_city(location):

    location = str(location).strip()

    if not location:
        return "Unknown"

    city = location.split(",")[0].strip()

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


def clean(df):

    df = df.rename(columns={
        "id": "job_id",
        "company.display_name": "company",
        "location.display_name": "location_raw",
        "category.label": "category",
        "redirect_url": "url",
        "created": "posted_date",
    })

    keep = [
        "job_id", "title", "company", "location_raw",
        "category", "salary_min", "salary_max",
        "posted_date", "description", "url",
        "search_role", "fetched_at"
    ]

    df = df[[c for c in keep if c in df.columns]].copy()

    df["posted_date"] = pd.to_datetime(
        df["posted_date"], errors="coerce", utc=True
    ).dt.date

    df["job_id"] = df["job_id"].astype(str)

    df = df.drop_duplicates(subset="job_id")
    df = df.drop_duplicates(
        subset=["title", "company", "location_raw"]
    )

    df["title"] = df["title"].fillna("").str.strip()
    df["company"] = df["company"].fillna("Unknown").str.strip()

    df["location_raw"] = df["location_raw"].fillna("").str.strip()

    df["city"] = df["location_raw"].apply(standardize_city)

    df["role_clean"] = df["title"].apply(standardize_title)

    df["experience_level"] = df["title"].apply(experience_level)

    return df


if __name__ == "__main__":

    df = clean(load_latest_raw())

    print("\nCleaned Data Preview:")
    print(df.head())

    print("\nDataset Shape:")
    print(df.shape)

    os.makedirs("data", exist_ok=True)

    df.to_csv("data/clean_jobs.csv", index=False)

    print("\nCleaned data saved successfully!")

    print("\nStandardized Job Roles:")
    print(df["role_clean"].value_counts())

    print("\nExperience Level Distribution:")
    print(df["experience_level"].value_counts())
