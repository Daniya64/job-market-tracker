# Job Market Tracker

A Python-based job market analysis project that collects job postings from multiple sources, cleans and standardizes the data, extracts required skills, and analyzes job-market trends.

## Project Overview

The Job Market Tracker collects job listings from different job platforms and processes them into a structured dataset. The project focuses on understanding job-market demand, identifying popular technical skills, analyzing salary information, and exploring job opportunities across roles and locations.

## Technologies Used

- **Python** – Data extraction and processing
- **Pandas** – Data cleaning and manipulation
- **REST APIs** – Job data collection
- **Adzuna API** – Job listings
- **Arbeitnow API** – Job listings
- **Remotive API** – Remote job listings
- **Regex** – Skill extraction
- **Git & GitHub** – Version control

## Data Sources

| Source | Description |
|---|---|
| Adzuna | Job listings through API |
| Arbeitnow | Job listings through API |
| Remotive | Remote job listings through API |

## Project Structure

```text
job-market-tracker/
│
├── src/
│   ├── __init__.py
│   ├── extract.py
│   ├── transform.py
│   └── skills.py
│
├── data/
│   ├── raw/
│   ├── clean_jobs.csv
│   └── job_skills.csv
│
├── .gitignore
├── requirements.txt
└── README.md
```

*Note: The `data/` directory is kept locally and may not be fully tracked on GitHub, depending on `.gitignore` settings.*

## Work Completed

### 1. Job Data Extraction

- Integrated three job APIs: Adzuna, Arbeitnow, and Remotive.
- Collected job listings from multiple sources.
- Combined the extracted records into a common dataset.
- Stored raw job data in JSON format.

### 2. Data Cleaning and Transformation

- Removed duplicate job records using job IDs and job details.
- Standardized job titles into categories:
  - Data Analyst
  - Business Analyst
  - Data Scientist
  - Data Engineer
  - BI Developer
  - Other
- Standardized city names, including Bangalore to Bengaluru and Gurgaon to Gurugram.
- Classified experience levels as Fresher/Junior, Senior, or Not specified.
- Handled missing salary information.
- Converted salary values into LPA for analysis, assuming the source amounts represent annual INR salaries.
- Calculated average salary using minimum and maximum salary values.
- Identified potential salary outliers.

### 3. Skill Extraction

- Created a skill extraction module using Python regular expressions.
- Extracted technical and analytical skills from available job descriptions.
- Used word-boundary matching to reduce incorrect matches.
- Generated a separate job-skills dataset.

**Important:** Some job descriptions are shortened previews. Skill analysis is therefore based on the description text available from the APIs, not necessarily the complete job posting.

## Current Dataset Summary

| Metric | Result |
|---|---:|
| Raw job records | 534 |
| Cleaned job records | 505 |
| Duplicate records removed | 29 |
| Extracted job-skill records | 233 |
| Unique skills identified | 29 |
| Jobs with salary information | 34 |

### Job Role Distribution

| Job Role | Jobs |
|---|---:|
| Other | 355 |
| Data Engineer | 42 |
| Data Analyst | 36 |
| Business Analyst | 35 |
| BI Developer | 22 |
| Data Scientist | 15 |

### Experience Level Distribution

| Experience Level | Jobs |
|---|---:|
| Not specified | 281 |
| Senior | 214 |
| Fresher/Junior | 10 |

### City Distribution

| City | Jobs |
|---|---:|
| Not specified | 209 |
| Bengaluru | 111 |
| Other | 44 |
| Hyderabad | 42 |
| Pune | 40 |
| Chennai | 25 |
| Mumbai | 25 |
| Gurugram | 9 |

### Salary Analysis

- Jobs with salary information: 34 out of 505 (6.73%).
- Jobs without salary information: 93.27%.
- Average salary midpoint: 15.71 LPA.
- Median salary midpoint: 11 LPA.
- Minimum salary midpoint: 1.1 LPA.
- Maximum salary midpoint: 50 LPA.
- Potential salary outliers identified: 0.

*Salary figures are converted using the assumption that source salary amounts represent annual INR. The source data inspected so far does not explicitly establish the currency or pay period, so this assumption should be verified before treating the figures as confirmed.*

## Top Skills Identified

| Skill | Job-Skill Matches |
|---|---:|
| Power BI | 43 |
| SQL | 32 |
| Data Engineering | 23 |
| ETL | 16 |
| Machine Learning | 15 |
| Python | 14 |
| Data Visualization | 12 |
| Data Analysis | 12 |
| Azure | 10 |
| AWS | 8 |

## Data Quality Summary

| Check | Result |
|---|---:|
| Total raw records | 534 |
| Total cleaned records | 505 |
| Duplicates removed | 29 |
| Missing salary information | 93.27% |
| Jobs categorized as Other | 70.30% |
| Experience not specified | 55.64% |
| Salary outliers | 0 |

## Project Progress

- [x] Project setup and environment configuration
- [x] Job API integration
- [x] Raw job data extraction
- [x] Multi-source data collection
- [x] Data cleaning and deduplication
- [x] Job role standardization
- [x] Experience-level classification
- [x] City standardization
- [x] Salary cleaning and LPA conversion
- [x] Skill extraction
- [ ] SQL database integration
- [ ] Job-market analysis
- [ ] AWS cloud integration
- [ ] Interactive dashboard
- [ ] Final documentation and deployment

## Upcoming Work

1. Store and query cleaned job data using SQL.
2. Perform job-market analysis to identify role and skill demand.
3. Integrate AWS services for cloud-based data storage and querying.
4. Build an interactive dashboard to present job-market insights.
5. Complete project documentation and deployment.

## Project Goal

To develop an end-to-end job-market tracking and analysis pipeline that transforms raw job listings into useful insights about job roles, required skills, salaries, experience levels, and hiring trends.


Note: New Jobs Today may initially match Total Jobs
after a database reset. It will reflect daily additions
correctly as new daily snapshots accumulate.



count    349.000000
mean     497.968481
std       24.803518
min      117.000000
25%      500.000000
50%      500.000000
75%      500.000000
max      500.000000
Name: description, dtype: float64

salary_is_predicted
0    562
Name: count, dtype: int64