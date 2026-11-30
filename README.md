
# Live Job Market Tracker

## Problem
Freshers often struggle to understand which skills, cities, and job roles are currently in demand.

This project tracks data-related job postings in India daily and identifies current job market trends.

## Questions this project answers
1. How many Data Analyst jobs are open, and how is that trending weekly?
2. Which skills are most requested (SQL, Power BI, Python, Excel)?
3. Which cities hire the most?
4. What are the salary ranges by role and city?
5. Which companies hire the most?
6. What share of jobs are entry-level / fresher friendly?

## Project Scope

- **Roles:** Data Analyst, Business Analyst, Data Scientist, Power BI Developer
- **Country:** India
- **Cities:** Hyderabad, Bengaluru, Pune, Chennai, Mumbai, Delhi NCR
- **Update Frequency:** Daily
- **Data Source:** Adzuna API
- **Cloud Platform:** AWS
- **Goal:** Track job market trends, hiring demand, salary information, and job opportunities.


### Experience Level Classification

Experience levels are classified using job-title keywords.
This is a rule-based approach and may not accurately identify
the actual experience required in every job description.
Jobs without matching keywords are marked as "Not specified".


## Skill Extraction

- Implemented regex-based skill extraction using Python.
- Identified 29 unique technical and professional skills across 505 job postings.
- Generated a long-format job-skill dataset with 233 job-skill records.
- Analyzed frequently mentioned skills including Power BI, SQL, Python, ETL, and Machine Learning.

**Note:** Skill extraction is based on available job posting previews, as some API descriptions are limited to approximately 500 characters.
