-- 1. TOP SKILLS
SELECT skill, COUNT(*) AS jobs_mentioning
FROM job_skills
GROUP BY skill
ORDER BY jobs_mentioning DESC;


-- 2. SKILL DEMAND AS % OF DATA ANALYST JOBS
SELECT
    s.skill,
    ROUND(
        100.0 * COUNT(DISTINCT s.job_id) /
        (SELECT COUNT(*) FROM jobs
         WHERE role_clean = 'Data Analyst'), 1
    ) AS pct
FROM job_skills s
JOIN jobs j USING (job_id)
WHERE j.role_clean = 'Data Analyst'
GROUP BY s.skill
ORDER BY pct DESC;


-- 3. HIRING BY CITY
SELECT city, COUNT(*) AS openings
FROM jobs
GROUP BY city
ORDER BY openings DESC
LIMIT 10;


-- 4. SALARY BY ROLE
SELECT
    role_clean,
    COUNT(*) AS n,
    ROUND(AVG(salary_avg_lpa), 1) AS avg_lpa
FROM jobs
WHERE salary_avg_lpa IS NOT NULL
GROUP BY role_clean
HAVING COUNT(*) >= 10
ORDER BY avg_lpa DESC;


-- 5. TOP HIRING COMPANIES
SELECT company, COUNT(*) AS openings
FROM jobs
GROUP BY company
ORDER BY openings DESC
LIMIT 15;


-- 6. RANK CITIES WITHIN EACH ROLE
SELECT *
FROM (
    SELECT
        role_clean,
        city,
        COUNT(*) AS openings,
        RANK() OVER (
            PARTITION BY role_clean
            ORDER BY COUNT(*) DESC
        ) AS rnk
    FROM jobs
    GROUP BY role_clean, city
)
WHERE rnk <= 5
ORDER BY role_clean, rnk;


-- 7. SKILL PAIRS THAT APPEAR TOGETHER
SELECT
    a.skill AS skill_1,
    b.skill AS skill_2,
    COUNT(*) AS together
FROM job_skills a
JOIN job_skills b
    ON a.job_id = b.job_id
    AND a.skill < b.skill
GROUP BY a.skill, b.skill
ORDER BY together DESC
LIMIT 10;
