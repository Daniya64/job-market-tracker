# Job Market Tracker

An automated data analytics project that tracks job opportunities in India using the Adzuna API, Python, SQLite, GitHub Actions and Power BI.

## Project Overview

Job Market Tracker collects job postings, cleans and transforms job data, extracts relevant skills, stores structured records in SQLite and prepares datasets for Power BI analysis.

The project tracks four major job categories:

- Data Analyst
- Business Analyst
- Data Scientist
- Power BI Developer

Additional searches include junior, fresher, entry-level and trainee analyst roles.

GitHub Actions automates the data pipeline through scheduled daily executions.

## Problem Statement

Job seekers often find it difficult to understand current job market demand, identify frequently required skills, compare opportunities across locations and find salary information.

This project organizes job posting data into a structured analytical system to identify job market trends and provide useful insights for students and job seekers.

## Project Objectives

- Collect job postings using the Adzuna API.
- Track selected data-related job roles in India.
- Clean and transform raw job posting data.
- Extract important skills from job descriptions.
- Store structured job data in SQLite.
- Automate daily data collection using GitHub Actions.
- Analyse job demand, locations, salary availability and required skills.
- Build an interactive Power BI dashboard.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Data extraction and processing |
| Pandas | Data cleaning and transformation |
| Adzuna API | Job data collection |
| SQLite | Database storage |
| SQL | Data querying and analysis |
| GitHub Actions | Daily pipeline automation |
| Power BI | Interactive dashboard |
| Git and GitHub | Version control and project hosting |

## Project Architecture

Adzuna API  
↓  
Python ETL Pipeline  
↓  
Data Cleaning and Transformation  
↓  
Skills Extraction  
↓  
SQLite Database  
↓  
Power BI CSV Datasets  
↓  
Power BI Dashboard

GitHub Actions automatically triggers the Python pipeline on a scheduled basis.

## Project Structure

```text
job-market-tracker/
│
├── .github/
│   └── workflows/
│       └── daily.yml
│
├── dashboard/
│   └── job_tracker.pbix
│
├── data/
│   ├── raw/
│   ├── clean_jobs.csv
│   ├── jobs_powerbi.csv
│   ├── job_skills.csv
│   └── jobs.db
│
├── docs/
│   └── screenshots/
│
├── sql/
│   ├── schema.sql
│   └── analysis.sql
│
├── src/
│   ├── extract.py
│   ├── transform.py
│   ├── skills.py
│   ├── load.py
│   └── pipeline.py
│
├── .gitignore
├── README.md
└── requirements.txt
```

## Data Collection

The project uses the Adzuna API to collect job postings from India.

### Target Job Roles

- Data Analyst
- Business Analyst
- Data Scientist
- Power BI Developer
- Junior Data Analyst
- Data Analyst Fresher
- Entry Level Data Analyst
- Associate Analyst
- Trainee Analyst

Collected information includes available job titles, company names, locations, descriptions, salary information, posting dates and job URLs.

## ETL Process

### 1. Extract

- Connect to the Adzuna API.
- Retrieve job postings for selected search terms.
- Save raw API responses in dated JSON files.

### 2. Transform

- Clean job titles and text fields.
- Handle missing values.
- Remove duplicate job postings.
- Standardize job roles, cities and experience levels.
- Prepare structured datasets for Power BI.

### 3. Skills Extraction

- Extract technical and data-related skills from job titles and descriptions.
- Identify skills using predefined keywords.
- Generate job-skill records.

### 4. Load

- Store processed job records in SQLite.
- Maintain job and skill information.
- Update daily job market snapshots.

## Database

SQLite stores structured job market information.

The database contains three main tables:

- `jobs` – Job posting information.
- `job_skills` – Extracted skills associated with job postings.
- `daily_snapshot` – Daily job counts by role.

SQL queries are used to analyse job demand, skills, locations and salary-related information.

## Power BI Dashboard

The project includes an interactive Power BI dashboard with four analytical pages.

### Page 1 – Overview

- Job openings by role.
- Hiring companies.
- Jobs with salary information.
- Overall job market overview.

### Page 2 – Skills Analysis

- Frequently required skills.
- Skill demand across job postings.
- Comparison of important technical skills.

### Page 3 – Salary and Experience Analysis

- Jobs with salary information by city.
- Salary availability.
- Experience-level distribution.

### Page 4 – Company Analysis

- Top companies by job postings.
- Job opportunities by company.
- Company-level job market analysis.

The dashboard uses the generated Power BI datasets.

## Automation with GitHub Actions

GitHub Actions automates the daily data pipeline.

The scheduled workflow:

1. Runs the Python pipeline.
2. Collects updated job postings.
3. Cleans and transforms the data.
4. Extracts job skills.
5. Updates the SQLite database.
6. Commits updated Power BI datasets to GitHub.

Power BI can refresh its data connections after the repository datasets are updated.

## How to Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/Daniya64/job-market-tracker.git
```

### 2. Navigate to the project folder

```bash
cd job-market-tracker
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure API credentials

Create a `.env` file in the project root and add your Adzuna API credentials using the environment variable names expected by `src/extract.py`.

Do not upload your `.env` file to GitHub.

### 7. Run the pipeline

```bash
python -m src.pipeline
```

The pipeline extracts, cleans, analyses and loads job data into SQLite and generates datasets for Power BI.

## Key Insights

The analysis focuses on:

- Job demand across tracked roles.
- Locations with more job opportunities.
- Frequently required skills.
- Salary availability across postings.
- Changes in job posting activity over time.

Findings represent the tracked sample and not the entire Indian job market.

## Limitations

- The analysis depends on job postings available through the Adzuna API.
- Some job postings do not include salary information.
- Job descriptions may be incomplete or truncated.
- Skill extraction depends on available description text and predefined keywords.
- The tracked sample may not represent the entire Indian job market.
- Power BI needs to refresh after updated datasets are published.

## Future Improvements

- Integrate additional job data sources.
- Improve skill extraction using NLP techniques.
- Add more job roles and locations.
- Improve salary analysis.
- Add advanced job market trend analysis.

## Author

**Daniya Tabassum**

B.Tech Computer Science and Engineering

Interested in Data Analytics, Python, SQL and Business Intelligence.

## Acknowledgements

- [Adzuna API](https://developer.adzuna.com/) – Job posting data.
- [Microsoft Power BI](https://powerbi.microsoft.com/) – Data visualization.
- [GitHub Actions](https://docs.github.com/en/actions) – Workflow automation.

---

If you find this project useful, consider giving the repository a ⭐.
