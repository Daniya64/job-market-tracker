
CREATE TABLE IF NOT EXISTS jobs (
    job_id TEXT PRIMARY KEY,
    title TEXT,
    role_clean TEXT,
    company TEXT,
    city TEXT,
    category TEXT,
    experience_level TEXT,
    salary_min_lpa REAL,
    salary_max_lpa REAL,
    salary_avg_lpa REAL,
    posted_date TEXT,
    first_seen_date TEXT,
    last_seen_date TEXT,
    url TEXT
);

CREATE TABLE IF NOT EXISTS job_skills (
    job_id TEXT,
    skill TEXT,
    PRIMARY KEY (job_id, skill)
);

CREATE TABLE IF NOT EXISTS daily_snapshot (
    snapshot_date TEXT,
    role_clean TEXT,
    total_openings INTEGER,
    PRIMARY KEY (snapshot_date, role_clean)
);
