# 📊 Job Market Tracker – Automated Job Market Analytics

An end-to-end data analytics project that collects, processes, stores and analyses job opportunities across India using the **Adzuna API, Python, SQLite, GitHub Actions and Power BI**.

The project automates daily job data collection and provides insights into job demand, required skills, salary availability, experience levels, locations and hiring companies through an interactive Power BI dashboard.

## 🚀 Live Power BI Dashboard

**Explore the interactive Job Market Tracker dashboard:**

[**View Live Power BI Dashboard →**](https://app.powerbi.com/view?r=eyJrIjoiMjQwNDU4MGYtMDA3OC00ZDQyLTgxN2ItMzY0OThhOTE5NTNkIiwidCI6IjgwOGNjODNlLWE1NDYtNDdlNy1hMDNmLTczYTFlYmJhMjRmMyIsImMiOjEwfQ%3D%3D)

The dashboard is publicly accessible and includes four interactive analytical pages.

## 📌 Project Overview

Job Market Tracker is an automated data analytics solution designed to understand the Indian job market.

It collects job postings through the Adzuna API, cleans and transforms raw data, extracts relevant technical skills, stores structured information in SQLite and generates datasets for Power BI.

GitHub Actions automates the data pipeline through scheduled daily executions, while Power BI refreshes its data to display updated job market information.

### Target Job Roles

The project tracks the following major job categories:

- Data Analyst
- Business Analyst
- Data Scientist
- Power BI Developer
- Junior Data Analyst
- Data Analyst Fresher
- Entry Level Data Analyst
- Associate Analyst
- Trainee Analyst

## 🎯 Problem Statement

Job seekers often find it difficult to understand current job market demand, identify frequently required skills, compare job opportunities across locations and find salary information.

This project addresses these challenges by collecting and analysing job posting data to provide meaningful insights into current recruitment trends.

## 🎯 Project Objectives

- Collect job postings using the Adzuna API.
- Track data-related job opportunities across India.
- Clean and transform raw job posting data.
- Remove duplicate job records.
- Extract technical and analytical skills from job descriptions.
- Store structured job data in SQLite.
- Automate daily data collection using GitHub Actions.
- Analyse job demand, locations, salaries and experience levels.
- Develop an interactive Power BI dashboard.
- Monitor changes in job market activity over time.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data extraction and processing |
| Pandas | Data cleaning and transformation |
| Adzuna API | Job posting data collection |
| SQLite | Database management |
| SQL | Data querying and analysis |
| GitHub Actions | Daily pipeline automation |
| Power BI | Interactive data visualization |
| DAX | Dashboard calculations and measures |
| Git & GitHub | Version control and project hosting |

## 🏗️ Project Architecture

The project follows an automated ETL architecture.

```text
             Adzuna API
                 |
                 v
          Data Extraction
             (Python)
                 |
                 v
       Data Cleaning and
         Transformation
                 |
                 v
          Skills Extraction
                 |
                 v
           SQLite Database
                 |
                 v
          CSV Data Exports
                 |
                 v
          GitHub Repository
                 |
                 v
           Power BI Service
                 |
                 v
       Interactive Dashboard
```

**Automation:** GitHub Actions executes the Python pipeline on a scheduled basis and updates the repository datasets. Power BI Service uses scheduled refresh to retrieve the latest available data.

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
│   ├── raw/
│   ├── export/
│   │   ├── jobs.csv
│   │   ├── job_skills.csv
│   │   └── daily_snapshot.csv
│   │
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
│   ├── export.py
│   └── pipeline.py
│
├── .gitignore
├── README.md
└── requirements.txt
```

## 📥 Data Collection

The project uses the Adzuna API to retrieve job postings from India.

The API search process covers multiple data-related job roles, including fresher, junior, entry-level and trainee opportunities.

### Collected Information

Depending on the availability of each posting, the collected fields include:

- Job ID
- Job title
- Company name
- City
- Job category
- Job description
- Salary information
- Posting date
- Job URL

## ⚙️ ETL Pipeline

The project uses a Python-based ETL pipeline consisting of four major stages.

### 1. Extract

- Connect to the Adzuna API.
- Retrieve job postings for selected search terms.
- Collect job information from India.
- Save raw API responses.

### 2. Transform

- Clean job titles and text fields.
- Handle missing values.
- Remove duplicate job postings.
- Standardize job roles and locations.
- Classify experience levels.
- Process salary information.
- Prepare structured datasets.

### 3. Skills Extraction

- Extract technical and data-related skills from job descriptions.
- Identify skills using predefined keywords.
- Generate job-skill records.
- Analyse frequently requested skills.

Skills include Python, SQL, Excel, Power BI, Tableau and other relevant technologies.

### 4. Load and Export

- Store processed job records in SQLite.
- Maintain job and skill information.
- Update daily job market snapshots.
- Generate CSV datasets for Power BI and further analysis.

## 🗄️ Database Design

SQLite is used to store and maintain structured job market information.

The database contains three main tables:

| Table | Description |
|---|---|
| `jobs` | Job posting information |
| `job_skills` | Skills associated with job postings |
| `daily_snapshot` | Daily job counts by role |

SQL queries are used to analyse job demand, skills, locations and salary-related information.

## 📊 Power BI Dashboard

The project includes an interactive Power BI dashboard consisting of four analytical pages.

### Page 1 – Overview

Provides an overall view of the job market.

- Active job openings by role.
- Job opportunities across cities.
- Hiring companies.
- Jobs with salary information.
- Key job market indicators.

### Page 2 – Skills Analysis

Identifies important technical and analytical skills.

- Most frequently required skills.
- Skill demand across job postings.
- Comparison of technical skills.
- Interactive skill filtering.

### Page 3 – Salary and Experience Analysis

Analyses salary availability and experience requirements.

- Jobs with salary information by city.
- Salary-related job insights.
- Experience-level distribution.
- Fresher, junior, mid-level and senior opportunities.

### Page 4 – Companies and Jobs

Provides company-level job market analysis.

- Top 10 companies by job postings.
- Job opportunities by company.
- Company-level recruitment trends.
- Job posting analysis.

The dashboard uses CSV datasets generated by the Python ETL pipeline.

**[Open Live Power BI Dashboard](https://app.powerbi.com/view?r=eyJrIjoiMjQwNDU4MGYtMDA3OC00ZDQyLTgxN2ItMzY0OThhOTE5NTNkIiwidCI6IjgwOGNjODNlLWE1NDYtNDdlNy1hMDNmLTczYTFlYmJhMjRmMyIsImMiOjEwfQ%3D%3D)**

## 🔄 Automation with GitHub Actions

GitHub Actions automates the daily execution of the data pipeline.

### Automated Workflow

1. Trigger the scheduled GitHub Actions workflow.
2. Execute the Python ETL pipeline.
3. Collect updated job postings.
4. Clean and transform job data.
5. Extract relevant skills.
6. Update the SQLite database.
7. Generate updated CSV exports.
8. Commit updated datasets to GitHub.

Power BI Service uses scheduled refresh to retrieve the latest published datasets.

This reduces manual work and helps maintain an updated job market dashboard.

## ▶️ How to Run the Project Locally

### Prerequisites

- Python 3.12
- Git
- Adzuna API credentials

### 1. Clone the Repository

```bash
git clone https://github.com/Daniya64/job-market-tracker.git
```

### 2. Navigate to the Project Folder

```bash
cd job-market-tracker
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure API Credentials

Create a `.env` file in the project root and add your Adzuna API credentials using the environment variable names expected by `src/extract.py`.

**Important:** Never upload API credentials or your `.env` file to GitHub.

### 7. Execute the ETL Pipeline

```bash
python -m src.pipeline
```

The pipeline extracts, transforms, processes and stores job market information before generating datasets for analysis.

## 📈 Key Areas of Analysis

The project focuses on identifying:

- Job demand across different data-related roles.
- Cities with more job opportunities.
- Frequently required technical skills.
- Salary availability across job postings.
- Experience-level requirements.
- Hiring companies and their job postings.
- Changes in job posting activity over time.

All findings represent the collected Adzuna job posting sample and should not be interpreted as a complete representation of the Indian job market.

## ⚠️ Project Limitations

- Data availability depends on the Adzuna API.
- Some job postings do not provide salary information.
- Job descriptions may be incomplete or truncated.
- Skill extraction depends on predefined keywords and available descriptions.
- The collected sample may not represent the entire Indian job market.
- Power BI requires successful data refreshes to display newly published datasets.

## 🔮 Future Improvements

- Integrate additional job data sources.
- Improve skill extraction using NLP techniques.
- Add more job categories and locations.
- Improve salary analysis.
- Develop advanced job market trend analysis.
- Add more interactive analytics and visualizations.

## 👩‍💻 Author

**Shakilghar Daniya Tabassum**

B.Tech – Computer Science and Engineering

Interested in Data Analytics, Python, SQL, Business Intelligence and Data Visualization.

## 🙏 Acknowledgements

- [Adzuna API](https://developer.adzuna.com/) – Job posting data.
- [Microsoft Power BI](https://powerbi.microsoft.com/) – Data visualization and reporting.
- [GitHub Actions](https://docs.github.com/en/actions) – Workflow automation.
- [Python](https://www.python.org/) – Data processing and ETL development.

---

⭐ If you find this project useful, consider giving the repository a star!

**Project Repository:** [Daniya64/job-market-tracker](https://github.com/Daniya64/job-market-tracker)

**Live Dashboard:** [Job Market Tracker – Power BI](https://app.powerbi.com/view?r=eyJrIjoiMjQwNDU4MGYtMDA3OC00ZDQyLTgxN2ItMzY0OThhOTE5NTNkIiwidCI6IjgwOGNjODNlLWE1NDYtNDdlNy1hMDNmLTczYTFlYmJhMjRmMyIsImMiOjEwfQ%3D%3D)
