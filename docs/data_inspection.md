
# Job Market Tracker - Data Inspection

## 1. Available Fields
- id
- title
- company
- location
- salary_min
- salary_max
- salary_is_predicted
- description
- created
- redirect_url
- category
- contract_type
- contract_time
- latitude
- longitude
- adref

## 2. Nested Fields
- company: display_name
- location: display_name, area
- category: tag, label

## 3. Missing Salary Information
Salary information is not available for every job.
Some jobs contain both salary_min and salary_max,
some contain only one, and others have no salary data.

## 4. Description Format
Descriptions contain text snippets and may be truncated.
They are not always complete job descriptions.

## 5. Unique Job Identifier
- Primary ID: id
- Secondary reference: adref

The id field will be used for duplicate detection.
