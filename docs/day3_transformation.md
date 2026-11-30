
# Day 3 - Data Cleaning and Transformation

## 1. Dataset Summary
- Raw records: 534
- Cleaned records: 505
- Columns after transformation: 15
- Duplicate records removed: 29

## 2. Location Standardization
- Bangalore renamed to Bengaluru.
- Mumbai and other city variations standardized.
- India retained as a location where city information was unavailable.
- Created a standardized city column.

## 3. Job Role Standardization

| Job Role | Count |
|---|---:|
| Other | 355 |
| Data Engineer | 42 |
| Data Analyst | 36 |
| Business Analyst | 35 |
| BI Developer | 22 |
| Data Scientist | 15 |

## 4. Experience Level Distribution

| Experience Level | Count |
|---|---:|
| Not specified | 281 |
| Senior | 214 |
| Fresher/Junior | 10 |

## 5. New Columns Created
- city
- role_clean
- experience_level

## 6. Observations
- 29 records were removed during deduplication.
- Most job titles were classified as Other.
- Senior jobs account for 214 records.
- Only 10 jobs were identified as Fresher/Junior.
- Experience classification is based on title keywords and may not reflect actual job requirements.

## 7. Output
Cleaned dataset saved as:
data/clean_jobs.csv

Total cleaned records: 505
