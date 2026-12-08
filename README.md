# 📊 JobPulse – Live Job Market Tracker

An automated data analytics project that tracks job opportunities in India using the Adzuna API, Python, SQLite, GitHub Actions and Power BI.

## 📌 Project Overview

JobPulse is a data analytics project designed to collect, process and analyse job market data in India.

The project tracks job postings across four major roles:

- Data Analyst
- Business Analyst
- Data Scientist
- Power BI Developer

It collects job information through the Adzuna API, processes the data using Python, stores it in an SQLite database and generates CSV files for Power BI visualization.

GitHub Actions automates the data pipeline through scheduled daily executions, helping track changes in job postings over time.

## 🎯 Problem Statement

Job seekers often find it difficult to understand current job market demand, identify frequently required skills, compare opportunities across locations and find salary information.

This project aims to organize job posting data into a structured analytical system to identify job market trends and provide useful insights for students and job seekers.

## 🎯 Project Objectives

- Collect job postings from the Adzuna API.
- Track selected data-related job roles in India.
- Clean and transform raw job posting data.
- Identify important skills mentioned in job descriptions.
- Store structured job data in SQLite.
- Automate daily data collection using GitHub Actions.
- Analyse job demand, locations, salary availability and required skills.
- Build an interactive Power BI dashboard.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Data extraction and processing |
| Pandas | Data cleaning and transformation |
| Adzuna API | Job data collection |
| SQLite | Database storage |
| SQL | Data querying and analysis |
| GitHub Actions | Daily pipeline automation |
| Power BI | Interactive dashboard |
| Git & GitHub | Version control and project hosting |

## 🏗️ Project Architecture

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
CSV Export  
↓  
Power BI Dashboard

GitHub Actions automatically triggers the Python pipeline on a scheduled basis.

## 📂 Project Structure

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
│   ├── export/
│   │   ├── jobs.csv
│   │   ├── job_skills.csv
│   │   └── daily_snapshot.csv
│   │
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
│   ├── export.py
│   └── pipeline.py
│
├── .gitignore
├── README.md
└── requirements.txt
```

## ⚙️ Data Collection

The project uses the Adzuna API to collect job postings from India.

### Target Job Roles

- Data Analyst
- Business Analyst
- Data Scientist
- Power BI Developer

### Target Locations

- Hyderabad
- Bengaluru
- Pune
- Chennai
- Mumbai
- Delhi NCR

The collected job information includes available details such as job title, company, location, description, salary information, posting date and job URL.

## 🔄 ETL Process

### 1. Extract

- Connect to the Adzuna API.
- Retrieve job postings for the selected roles.
- Save raw API responses locally.

### 2. Transform

- Clean job titles and text fields.
- Handle missing values.
- Remove duplicate job postings.
- Standardize relevant fields.
- Extract skills from job descriptions.
- Prepare structured datasets.

### 3. Load

- Store processed job records in SQLite.
- Maintain job and skill information.
- Update daily snapshots for tracking job market changes.

### 4. Export

Generate CSV files for dashboard analysis:

- `jobs.csv`
- `job_skills.csv`
- `daily_snapshot.csv`

## 🗄️ Database

SQLite is used to store structured job market information.

The database supports:

- Job posting records.
- Extracted job skills.
- Daily job market snapshots.

SQL queries are used to analyse job demand, skills and salary-related information.

## 📊 Power BI Dashboard

The project includes an interactive Power BI dashboard with four analytical pages.

### Page 1 – Overview

- Active job openings by role.
- Top hiring companies.
- Jobs with salary information.
- Overall job market overview.

### Page 2 – Skills Analysis

- Frequently required skills.
- Skill demand across job postings.
- Comparison of important technical skills.

### Page 3 – Salary & Experience Analysis

- Jobs with salary information by city.
- Salary availability.
- Experience-level distribution.

### Page 4 – Company Analysis

- Top companies by job postings.
- Active job opportunities.
- Company-level job market analysis.

Dashboard screenshots will be added to the repository.

## 🤖 Automation with GitHub Actions

GitHub Actions is used to automate the data pipeline.

The scheduled workflow:

1. Runs the Python pipeline.
2. Collects updated job postings.
3. Cleans and transforms the data.
4. Updates the SQLite database.
5. Generates updated CSV exports.
6. Commits and pushes changes when there are tracked updates.

This reduces the need to execute the entire pipeline manually every day.

## 🚀 How to Run Locally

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

The pipeline processes job data and updates the database and dashboard export files.

## 📈 Key Insights

Weekly insights will be added after collecting and validating multiple days of job market data.

The analysis will focus on:

- Job demand across tracked roles.
- Locations with more job opportunities.
- Frequently required skills.
- Salary availability across postings.
- Changes in job posting activity over time.

All findings will be described as insights from the tracked sample, not as a complete representation of the Indian job market.

## ⚠️ Limitations

- The analysis depends on job postings available through the Adzuna API.
- Some job postings may not include salary information.
- Job descriptions may be incomplete or truncated.
- Skill extraction depends on the available description text and predefined skill keywords.
- The tracked sample may not represent the entire Indian job market.
- Power BI data needs to be refreshed after the exported CSV files are updated.

## 🔮 Future Improvements

- Integrate additional job data sources.
- Improve skill extraction using NLP techniques.
- Add more job roles and locations.
- Improve salary analysis.
- Develop a Streamlit-based application.
- Add more advanced job market trend analysis.

## 👩‍💻 Author

**Daniya Tabassum**

B.Tech Computer Science and Engineering

Interested in Data Analytics, Python, SQL and Business Intelligence.

## ⭐ Acknowledgements

- [Adzuna API](https://developer.adzuna.com/) – Job posting data.
- [Microsoft Power BI](https://powerbi.microsoft.com/) – Data visualization.
- [GitHub Actions](https://docs.github.com/en/actions) – Workflow automation.

---

If you find this project useful, consider giving the repository a ⭐.

