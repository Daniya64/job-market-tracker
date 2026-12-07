
import pandas as pd
import json
import glob
import re
import os
import unicodedata


# ==========================================
# LOAD LATEST RAW JOB DATA
# ==========================================

def load_latest_raw():

    files = sorted(glob.glob("data/raw/jobs_*.json"))

    if not files:
        raise FileNotFoundError(
            "No raw job files found in data/raw/"
        )

    file = files[-1]

    print("Loading:", file)

    with open(file, encoding="utf-8") as f:
        data = json.load(f)

    return pd.json_normalize(data)


# ==========================================
# STANDARDIZE CITY NAMES
# ==========================================

CITY_MAP = {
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


def city_from_area(area):

    if not isinstance(area, list):
        return "India (unspecified)"

    if len(area) >= 3:
        return area[-1]

    if len(area) == 2 and area[-1] != "India":
        return area[-1]

    return "India (unspecified)"


def standardize_city(city):

    city = str(city).strip()

    return CITY_MAP.get(city, city)


# ==========================================
# CLEAN AND FIX JOB TITLES
# ==========================================

def clean_title(title):

    if pd.isna(title):
        return ""

    title = str(title).strip()

    # Fix common encoding problems
    replacements = {
        "â€“": "-",
        "â€”": "-",
        "â€": " - ",
        "â€™": "'",
        "â€˜": "'",
        "â€œ": '"',
        "â€": '"',
        "Â": "",
        "\u0096": "-",
        "\u0097": "-"
    }

    for wrong, correct in replacements.items():
        title = title.replace(wrong, correct)

    # Remove control characters
    title = "".join(
        char for char in title
        if unicodedata.category(char) != "Cc"
    )

    # Clean extra spaces
    title = re.sub(r"\s+", " ", title)

    return title.strip()


# ==========================================
# STANDARDIZE JOB TITLES / ROLES
# ==========================================

def standardize_title(t):

    t = str(t).lower()

    if re.search(r"data\s*scien", t):
        return "Data Scientist"

    if re.search(r"data\s*analy|analytics", t):
        return "Data Analyst"

    if re.search(
        r"power\s*-?bi|\bbi\b|tableau|business intelligence",
        t
    ):
        return "BI Developer"

    if re.search(
        r"business\s+(operations\s+)?analyst",
        t
    ):
        return "Business Analyst"

    return "Other"


# ==========================================
# IDENTIFY EXPERIENCE LEVEL
# ==========================================

def experience_level(title, desc):

    text = f"{title} {desc}".lower()

    if re.search(
        r"fresher|entry[- ]level|intern|trainee|graduate|junior",
        text
    ):
        return "Fresher/Junior"

    match = re.search(
        r"(\d{1,2})\s*(?:\+|-|–|to)?\s*\d{0,2}\s*(?:years|yrs)",
        text
    )

    if match:

        years = int(match.group(1))

        if years <= 2:
            return "Fresher/Junior"

        elif years <= 5:
            return "Mid"

        else:
            return "Senior"

    if re.search(
        r"senior|sr\.|lead|manager|principal|head",
        text
    ):
        return "Senior"

    return "Not specified"


# ==========================================
# CLEAN SALARY INFORMATION
# ==========================================

def add_salary(df):

    df["salary_min"] = pd.to_numeric(
        df["salary_min"],
        errors="coerce"
    )

    df["salary_max"] = pd.to_numeric(
        df["salary_max"],
        errors="coerce"
    )

    # Invalid salary values become missing
    df.loc[
        df["salary_min"] <= 0,
        "salary_min"
    ] = float("nan")

    df.loc[
        df["salary_max"] <= 0,
        "salary_max"
    ] = float("nan")

    # Convert salary into LPA
    df["salary_min_lpa"] = df["salary_min"] / 100000

    df["salary_max_lpa"] = df["salary_max"] / 100000

    # Calculate average from available salary values
    df["salary_avg_lpa"] = df[
        ["salary_min_lpa", "salary_max_lpa"]
    ].mean(axis=1)

    # Identify salary outliers
    df["salary_outlier"] = (
        (df["salary_avg_lpa"] < 1) |
        (df["salary_avg_lpa"] > 80)
    )

    # Remove outlier salary values
    df.loc[
        df["salary_outlier"],
        [
            "salary_min_lpa",
            "salary_max_lpa",
            "salary_avg_lpa"
        ]
    ] = float("nan")

    # Salary availability
    df["has_salary"] = df["salary_avg_lpa"].notna()

    return df


# ==========================================
# GROUP SMALL CITIES
# ==========================================

def group_small_cities(df):

    city_counts = df["city"].value_counts()

    small_cities = city_counts[
        (city_counts < 5) &
        (city_counts.index != "India (unspecified)")
    ].index

    df.loc[
        df["city"].isin(small_cities),
        "city"
    ] = "Other cities"

    return df


# ==========================================
# MAIN CLEANING FUNCTION
# ==========================================

def clean(df):

    original_rows = len(df)

    df = df.rename(columns={
        "id": "job_id",
        "company.display_name": "company",
        "location.display_name": "location_raw",
        "category.label": "category",
        "redirect_url": "url",
        "created": "posted_date"
    })

    keep = [
        "job_id",
        "title",
        "company",
        "location_raw",
        "location.area",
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

    # Ensure required columns exist
    required_columns = [
        "job_id",
        "title",
        "company",
        "salary_min",
        "salary_max",
        "salary_is_predicted",
        "description",
        "location.area",
        "location_raw",
        "category",
        "posted_date",
        "url",
        "search_role",
        "fetched_at"
    ]

    for col in required_columns:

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

    df = df.drop_duplicates(
        subset="job_id"
    )

    df = df.drop_duplicates(
        subset=["title", "company", "location_raw"]
    )

    duplicates_removed = before_duplicates - len(df)

    # Clean text columns
    df["title"] = df["title"].apply(clean_title)
    df["title"] = df["title"].str.encode("ascii", "ignore").str.decode("ascii").str.strip()

    df["company"] = (
        df["company"].fillna("Unknown").astype(str).str.strip()
    )

    df["location_raw"] = (
        df["location_raw"].fillna("").astype(str).str.strip()
    )

    df["description"] = (
        df["description"].fillna("").astype(str)
    )

    # Extract and standardize city
    df["city"] = df["location.area"].apply(
        city_from_area
    ).apply(standardize_city)

    df = group_small_cities(df)

    # Separate display column for Power BI
    df["city_display"] = df["city"].replace({
        "India (unspecified)": "Not specified",
        "Other cities": "Not specified"
    })

    # Standardize roles
    df["role_clean"] = df["title"].apply(
        standardize_title
    )

    # Remove irrelevant roles
    before_role_filter = len(df)

    df = df[
        df["role_clean"] != "Other"
    ].copy()

    removed_other = before_role_filter - len(df)

    # Identify experience levels
    df["experience_level"] = df.apply(
        lambda row: experience_level(
            row["title"],
            row["description"]
        ),
        axis=1
    )

    # Clean salary information
    df = add_salary(df)

    # Standardize salary prediction flag
    df["salary_is_predicted"] = pd.to_numeric(
        df["salary_is_predicted"],
        errors="coerce"
    ).fillna(0).astype(int)

    # Store quality information
    df.attrs["original_rows"] = original_rows

    df.attrs["duplicates_removed"] = duplicates_removed

    df.attrs["removed_other"] = removed_other

    return df


# ==========================================
# MAIN PIPELINE
# ==========================================

def main():

    raw_df = load_latest_raw()

    df = clean(raw_df)

    os.makedirs("data", exist_ok=True)

    # Save complete cleaned dataset
    df.to_csv(
        "data/clean_jobs.csv",
        index=False
    )

    # Power BI export columns
    powerbi_columns = [
        "job_id",
        "title",
        "company",
        "location_raw",
        "city",
        "city_display",
        "category",
        "role_clean",
        "experience_level",
        "salary_min_lpa",
        "salary_max_lpa",
        "salary_avg_lpa",
        "has_salary",
        "salary_outlier",
        "salary_is_predicted",
        "posted_date",
        "url",
        "search_role",
        "fetched_at"
    ]

    powerbi_df = df[
        [
            col for col in powerbi_columns
            if col in df.columns
        ]
    ].copy()

    powerbi_df.to_csv(
        "data/jobs_powerbi.csv",
        index=False
    )

    # ======================================
    # REPORTS
    # ======================================

    print("\n========== CLEANED DATA PREVIEW ==========")

    print(df.head())

    print("\nDataset Shape:")
    print(df.shape)

    print("\nPower BI Dataset Shape:")
    print(powerbi_df.shape)

    print("\n========== STANDARDIZED JOB ROLES ==========")

    print(df["role_clean"].value_counts())

    print("\n========== EXPERIENCE LEVEL ==========")

    print(df["experience_level"].value_counts())

    print("\n========== CITY DISTRIBUTION ==========")

    print(df["city"].value_counts())

    print("\n========== CITY DISPLAY DISTRIBUTION ==========")

    print(df["city_display"].value_counts())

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

    print("\nZero minimum salaries:")

    print(
        (df["salary_min_lpa"] == 0).sum()
    )

    print("\nSalary prediction distribution:")

    print(
        df["salary_is_predicted"].value_counts(dropna=False)
    )

    print("\n========== DATA QUALITY REPORT ==========")

    print("Total raw rows:", df.attrs["original_rows"])

    print("Total cleaned rows:", len(df))

    print("Duplicates removed:", df.attrs["duplicates_removed"])

    print("Other roles removed:", df.attrs["removed_other"])

    print(
        "Missing salary:",
        round(
            df["salary_avg_lpa"].isna().mean() * 100,
            2
        ),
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

    print("\nFiles saved successfully:")

    print("1. data/clean_jobs.csv")

    print("2. data/jobs_powerbi.csv")

    print("\nCleaning pipeline completed successfully!")


if __name__ == "__main__":
    main()
