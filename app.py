
import streamlit as st
import pandas as pd
import plotly.express as px
import requests
import time
from io import BytesIO
from streamlit_autorefresh import st_autorefresh

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------

st.set_page_config(
    page_title="Job Market Tracker",
    page_icon="📊",
    layout="wide"
)

# --------------------------------------------------
# AUTOMATIC REFRESH
# --------------------------------------------------

st_autorefresh(
    interval=60 * 1000,
    key="job_market_auto_refresh"
)

# --------------------------------------------------
# SETTINGS
# --------------------------------------------------

BASE = (
    "https://raw.githubusercontent.com/"
    "Daniya64/job-market-tracker/main/data/export/"
)

JOBS_URL = BASE + "jobs.csv"
SKILLS_URL = BASE + "job_skills.csv"
SNAPSHOT_URL = BASE + "daily_snapshot.csv"

UNKNOWN_CITIES = [
    "India (unspecified)",
    "Other cities",
    "Not specified",
    "Other"
]

CONCEPT_SKILLS = [
    "Data Analysis",
    "Data Visualization",
    "Data Engineering",
    "Communication",
    "CSS",
    "React",
    "Java"
]

DS_SKILLS = [
    "Machine Learning",
    "Deep Learning",
    "TensorFlow",
    "PyTorch",
    "Scikit-learn"
]

V2_START_DATE = "2026-12-08"

BAR_COLOR = "#20B2AA"

CHART_COLORS = [
    "#20B2AA",
    "#3498DB",
    "#9B59B6",
    "#F39C12",
    "#E67E22",
    "#2ECC71",
    "#E74C3C"
]

# --------------------------------------------------
# CUSTOM STYLE
# --------------------------------------------------

st.markdown("""
<style>
    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }

    h1 {
        color: #20B2AA;
        font-weight: 800;
    }

    h2, h3 {
        color: #35C9B8;
    }

    [data-testid="stMetric"] {
        background-color: rgba(32, 178, 170, 0.08);
        border: 1px solid rgba(32, 178, 170, 0.35);
        padding: 15px;
        border-radius: 10px;
    }

    [data-testid="stSidebar"] {
        border-right: 1px solid rgba(32, 178, 170, 0.3);
    }
</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# LOAD LATEST GITHUB CSV DATA
# --------------------------------------------------

@st.cache_data(ttl=50)
def load_csv(url):

    response = requests.get(
        url,
        params={"refresh": int(time.time())},
        headers={
            "Cache-Control": "no-cache",
            "Pragma": "no-cache"
        },
        timeout=30
    )

    response.raise_for_status()

    return pd.read_csv(BytesIO(response.content))


def clean_text(series):
    return (
        series.fillna("")
        .astype(str)
        .str.encode("ascii", "ignore")
        .str.decode("ascii")
        .str.strip()
    )


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.title("📊 JOB MARKET TRACKER")
st.subheader("Live Job Market Tracker — India")

st.caption(
    "Tracks job postings from the Adzuna API, "
    "refreshed daily through GitHub Actions."
)

refresh_col, status_col = st.columns([1, 3])

with refresh_col:
    if st.button("🔄 Refresh Latest Data"):
        st.cache_data.clear()
        st.rerun()

with status_col:
    st.caption("Dashboard automatically checks for updated GitHub data every 60 seconds.")

# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

try:
    jobs = load_csv(JOBS_URL)
except Exception as e:
    st.error(f"Could not load jobs.csv from GitHub: {e}")
    st.stop()

if jobs.empty:
    st.warning("No job records are currently available.")
    st.stop()

required_columns = [
    "job_id",
    "title",
    "role_clean",
    "company",
    "city",
    "experience_level",
    "salary_avg_lpa",
    "posted_date",
    "last_seen_date",
    "is_active"
]

missing_columns = [
    col for col in required_columns
    if col not in jobs.columns
]

if missing_columns:
    st.error(f"Missing columns in jobs.csv: {missing_columns}")
    st.stop()

jobs["title"] = clean_text(jobs["title"])

last_updated = pd.to_datetime(
    jobs["last_seen_date"],
    errors="coerce"
).max()

if pd.notna(last_updated):
    st.caption(f"Latest job activity date: {last_updated:%d-%b-%Y}")

# --------------------------------------------------
# ACTIVE JOBS
# --------------------------------------------------

base = jobs.copy()

if "is_active" in base.columns:
    active_values = base["is_active"].astype(str).str.lower()
    base = base[active_values.isin(["true", "1"])]

# IMPORTANT:
# Do not restrict roles to four categories.
# Include all active jobs so the dashboard can show
# the complete active job count.

# --------------------------------------------------
# SIDEBAR FILTERS
# --------------------------------------------------

st.sidebar.header("🔎 Filter Jobs")

roles = sorted(
    base["role_clean"].dropna().astype(str).unique()
)

selected_roles = st.sidebar.multiselect(
    "Job Role",
    roles,
    default=roles
)

city_options = sorted(
    city for city in base["city"].dropna().astype(str).unique()
    if city not in UNKNOWN_CITIES
)

selected_cities = st.sidebar.multiselect(
    "City",
    city_options
)

exp_options = sorted(
    base["experience_level"].dropna().astype(str).unique()
)

selected_exp = st.sidebar.multiselect(
    "Experience Level",
    exp_options
)

search = st.sidebar.text_input("Search Job Title or Company")

include_ds = st.sidebar.checkbox(
    "Include data science skills (ML, Deep Learning)",
    value=False
)

filtered = base[
    base["role_clean"].astype(str).isin(selected_roles)
]

if selected_cities:
    filtered = filtered[
        filtered["city"].astype(str).isin(selected_cities)
    ]

if selected_exp:
    filtered = filtered[
        filtered["experience_level"].astype(str).isin(selected_exp)
    ]

if search:
    mask = (
        filtered[["title", "company"]]
        .fillna("")
        .astype(str)
        .apply(
            lambda col: col.str.contains(
                search,
                case=False,
                na=False
            )
        )
        .any(axis=1)
    )

    filtered = filtered[mask]

if filtered.empty:
    st.warning("No jobs match the selected filters.")
    st.stop()

# --------------------------------------------------
# KPI CARDS
# --------------------------------------------------

known_city = filtered[
    ~filtered["city"].isin(UNKNOWN_CITIES)
]

salary_avg = pd.to_numeric(
    filtered["salary_avg_lpa"],
    errors="coerce"
)

fresher_count = (
    filtered["experience_level"] == "Fresher/Junior"
).sum()

c1, c2, c3, c4, c5 = st.columns(5)

c1.metric("Active Openings", f"{len(filtered):,}")
c2.metric("Companies", f"{filtered['company'].nunique():,}")
c3.metric("Cities", f"{known_city['city'].nunique():,}")
c4.metric("Fresher/Junior Jobs", f"{fresher_count:,}")
c5.metric("Jobs With Salary", f"{salary_avg.notna().sum():,}")

st.divider()

# --------------------------------------------------
# ROLE AND CITY CHARTS
# --------------------------------------------------

left, right = st.columns(2)

with left:

    st.subheader("Openings by Role")

    role_data = (
        filtered["role_clean"]
        .value_counts()
        .reset_index()
    )

    role_data.columns = ["Role", "Jobs"]

    fig = px.bar(
        role_data,
        x="Role",
        y="Jobs",
        text="Jobs",
        color_discrete_sequence=[BAR_COLOR],
        template="plotly_dark"
    )

    fig.update_traces(textposition="outside")

    fig.update_layout(
        xaxis_title="Role",
        yaxis_title="Number of Jobs",
        showlegend=False
    )

    st.plotly_chart(fig, use_container_width=True)


with right:

    st.subheader("Openings by City")

    city_data = (
        known_city["city"]
        .value_counts()
        .head(10)
        .reset_index()
    )

    city_data.columns = ["City", "Jobs"]

    fig = px.bar(
        city_data.sort_values("Jobs"),
        x="Jobs",
        y="City",
        orientation="h",
        text="Jobs",
        color_discrete_sequence=[BAR_COLOR],
        template="plotly_dark"
    )

    fig.update_traces(textposition="outside")

    fig.update_layout(
        xaxis_title="Number of Jobs",
        yaxis_title="City",
        showlegend=False
    )

    st.plotly_chart(fig, use_container_width=True)

    st.caption(
        f"Jobs with city information: "
        f"{len(known_city):,} of {len(filtered):,}"
    )

# --------------------------------------------------
# EXPERIENCE LEVEL
# --------------------------------------------------

st.divider()
st.subheader("Experience Level")

exp_data = (
    filtered.groupby(
        ["role_clean", "experience_level"]
    )
    .size()
    .reset_index(name="Jobs")
)

fig = px.bar(
    exp_data,
    x="role_clean",
    y="Jobs",
    color="experience_level",
    barmode="relative",
    labels={
        "role_clean": "Role",
        "experience_level": "Experience"
    },
    color_discrete_sequence=CHART_COLORS,
    template="plotly_dark"
)

fig.update_layout(
    barnorm="percent",
    yaxis_title="Share of Jobs (%)"
)

st.plotly_chart(fig, use_container_width=True)

st.caption(
    "Experience level is rule-based using keywords and years mentioned, "
    "so treat it as an estimate."
)

# --------------------------------------------------
# SALARY
# --------------------------------------------------

st.divider()
st.subheader("Salary Overview")

sal = filtered.copy()

sal["salary_avg_lpa"] = pd.to_numeric(
    sal["salary_avg_lpa"],
    errors="coerce"
)

sal = sal.dropna(subset=["salary_avg_lpa"])

if not sal.empty:

    s1, s2 = st.columns(2)

    s1.metric(
        "Average Salary",
        f"{sal['salary_avg_lpa'].mean():.1f} LPA"
    )

    s2.metric(
        "Based on",
        f"{len(sal)} jobs",
        f"{len(sal) / len(filtered):.1%} of postings"
    )

    role_salary = (
        sal.groupby("role_clean")["salary_avg_lpa"]
        .agg(["count", "mean"])
        .round(1)
        .reset_index()
    )

    role_salary.columns = [
        "Role",
        "Jobs With Salary",
        "Avg Salary (LPA)"
    ]

    a, b = st.columns(2)

    with a:
        st.dataframe(
            role_salary,
            hide_index=True,
            use_container_width=True
        )

    with b:

        fig = px.histogram(
            sal,
            x="salary_avg_lpa",
            nbins=15,
            labels={
                "salary_avg_lpa": "Average Salary (LPA)"
            },
            color_discrete_sequence=[BAR_COLOR],
            template="plotly_dark"
        )

        st.plotly_chart(fig, use_container_width=True)

    st.caption(
        "Only a small share of Indian postings disclose salary, "
        "so these figures are indicative only."
    )

else:
    st.info(
        "Salary information is not available for the selected jobs."
    )

# --------------------------------------------------
# SKILLS
# --------------------------------------------------

st.divider()
st.subheader("Most In-Demand Skills")

try:

    skills = load_csv(SKILLS_URL)

    job_skills = skills[
        skills["job_id"].isin(filtered["job_id"])
    ]

    jobs_with_skill = job_skills["job_id"].nunique()

    hidden = CONCEPT_SKILLS + (
        [] if include_ds else DS_SKILLS
    )

    job_skills = job_skills[
        ~job_skills["skill"].isin(hidden)
    ]

    skill_data = (
        job_skills["skill"]
        .value_counts()
        .head(12)
        .reset_index()
    )

    skill_data.columns = ["Skill", "Jobs"]

    if jobs_with_skill > 0 and not skill_data.empty:

        skill_data[
            "Share of jobs with skills detected (%)"
        ] = (
            skill_data["Jobs"] / jobs_with_skill * 100
        ).round(1)

        fig = px.bar(
            skill_data.sort_values("Jobs"),
            x="Jobs",
            y="Skill",
            orientation="h",
            text="Jobs",
            hover_data=[
                "Share of jobs with skills detected (%)"
            ],
            color_discrete_sequence=[BAR_COLOR],
            template="plotly_dark"
        )

        fig.update_traces(textposition="outside")

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.caption(
            f"Skills were detected in {jobs_with_skill:,} of "
            f"{len(filtered):,} postings "
            f"({jobs_with_skill / len(filtered):.0%}). "
            "Job descriptions from the API are often shortened, "
            "so read this as a ranking, not exact demand."
        )

    else:
        st.info(
            "No skill records available for the selected jobs."
        )

except Exception as e:
    st.info(f"Could not load skills data: {e}")

# --------------------------------------------------
# DAILY TREND
# --------------------------------------------------

st.divider()
st.subheader("Daily Openings Trend")

try:

    snaps = load_csv(SNAPSHOT_URL)

    snaps["snapshot_date"] = pd.to_datetime(
        snaps["snapshot_date"],
        errors="coerce"
    )

    snaps["total_openings"] = pd.to_numeric(
        snaps["total_openings"],
        errors="coerce"
    )

    snaps = snaps.dropna(
        subset=["snapshot_date", "total_openings"]
    )

    snaps = snaps[
        snaps["role_clean"].isin(selected_roles)
    ]

    snaps = snaps[
        snaps["snapshot_date"] >= pd.to_datetime(V2_START_DATE)
    ]

    trend = (
        snaps.groupby(
            ["snapshot_date", "role_clean"],
            as_index=False
        )["total_openings"]
        .sum()
    )

    if trend["snapshot_date"].nunique() >= 2:

        fig = px.line(
            trend,
            x="snapshot_date",
            y="total_openings",
            color="role_clean",
            markers=True,
            labels={
                "snapshot_date": "Date",
                "total_openings": "Openings",
                "role_clean": "Role"
            },
            color_discrete_sequence=CHART_COLORS,
            template="plotly_dark"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    else:
        st.info(
            "The trend line appears once at least 2 daily runs "
            f"are collected. Tracking started on {V2_START_DATE}."
        )

except Exception as e:
    st.info(f"Could not load daily snapshot data: {e}")

# --------------------------------------------------
# JOB LISTINGS
# --------------------------------------------------

st.divider()
st.subheader("Job Listings")

cols = [
    "title",
    "company",
    "city",
    "role_clean",
    "experience_level",
    "salary_avg_lpa",
    "posted_date",
    "url"
]

cols = [
    col for col in cols
    if col in filtered.columns
]

listing = (
    filtered.sort_values(
        "posted_date",
        ascending=False
    )[cols]
    .head(100)
)

st.dataframe(
    listing,
    use_container_width=True,
    hide_index=True,
    column_config={
        "url": st.column_config.LinkColumn(
            "Link",
            display_text="View job"
        ),
        "salary_avg_lpa": st.column_config.NumberColumn(
            "Avg Salary (LPA)",
            format="%.1f"
        ),
        "role_clean": "Role",
        "experience_level": "Experience"
    }
)

st.caption("Showing the 100 most recent matching jobs.")

# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "Jobs data powered by Adzuna | "
    "Pipeline: Python, SQLite, GitHub Actions | "
    "Dashboard: Job Market Tracker"
)
