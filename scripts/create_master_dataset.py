import pandas as pd
import numpy as np
from pathlib import Path
import warnings

warnings.filterwarnings("ignore")



PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATA_DIR = PROJECT_ROOT / "data"

CLEANED_DIR = DATA_DIR / "cleaned"

OUTPUT_DIR = DATA_DIR / "dashboard"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)



coverage_path = CLEANED_DIR / "coverage_cleaned.csv"

incidence_path = CLEANED_DIR / "incidence_cleaned.csv"

cases_path = CLEANED_DIR / "reported_cases_cleaned.csv"

intro_path = CLEANED_DIR / "vaccine_intro_cleaned.csv"

schedule_path = CLEANED_DIR / "vaccine_schedule_cleaned.csv"

resource_path = CLEANED_DIR / "resource_allocation.csv"

summary_path = CLEANED_DIR / "executive_summary.csv"




def log(message):
    print("=" * 60)
    print(message)
    print("=" * 60)
    
    
def load_dataset(path, name):

    log(f"Loading {name}")

    df = pd.read_csv(path)

    print(f"Rows : {df.shape[0]}")

    print(f"Columns : {df.shape[1]}")

    return df


coverage = load_dataset(coverage_path, "Coverage")

incidence = load_dataset(incidence_path, "Incidence")

cases = load_dataset(cases_path, "Reported Cases")

intro = load_dataset(intro_path, "Vaccine Introduction")

schedule = load_dataset(schedule_path, "Vaccination Schedule")

resource = load_dataset(resource_path, "Resource Allocation")

summary = load_dataset(summary_path, "Executive Summary")

# Build a country-level WHO region lookup from available source datasets
country_region_lookup = (
    pd.concat(
        [
            intro[["iso_3_code", "countryname", "who_region"]].rename(
                columns={"iso_3_code": "code", "countryname": "name"}
            ),
            schedule[["iso_3_code", "countryname", "who_region"]].rename(
                columns={"iso_3_code": "code", "countryname": "name"}
            ),
        ],
        ignore_index=True,
    )
    .dropna(subset=["who_region"])
    .assign(who_region=lambda df: df["who_region"].astype(str).str.strip())
    .loc[lambda df: df["who_region"] != ""]
    .drop_duplicates(subset=["code", "name"])
    .copy()
)

region_lookup_by_code = country_region_lookup.drop_duplicates("code").set_index("code")["who_region"]
region_lookup_by_name = country_region_lookup.drop_duplicates("name").set_index("name")["who_region"]


# ==========================================================
# AGGREGATE COVERAGE DATA
# ==========================================================

log("Aggregating Coverage Dataset...")

coverage_agg = (
    coverage
    .groupby(["code", "name", "year"], as_index=False)
    .agg(
        avg_coverage=("coverage", "mean"),
        total_doses=("doses", "sum"),
        target_population=("target_number", "sum"),
        vaccine_count=("antigen", "nunique")
    )
)

print(coverage_agg.head())

print("\nCoverage Aggregated Shape:", coverage_agg.shape)

# ==========================================================
# AGGREGATE INCIDENCE DATA
# ==========================================================

log("Aggregating Incidence Dataset...")

incidence_agg = (
    incidence
    .groupby(["code", "name", "year"], as_index=False)
    .agg(
        avg_incidence=("incidence_rate", "mean"),
        max_incidence=("incidence_rate", "max"),
        disease_count=("disease", "nunique")
    )
)

print(incidence_agg.head())

print("\nIncidence Aggregated Shape:", incidence_agg.shape)

# ==========================================================
# AGGREGATE REPORTED CASES
# ==========================================================

log("Aggregating Reported Cases...")

cases_agg = (
    cases
    .groupby(["code", "name", "year"], as_index=False)
    .agg(
        total_cases=("cases", "sum"),
        average_cases=("cases", "mean")
    )
)

print(cases_agg.head())

print("\nCases Aggregated Shape:", cases_agg.shape)


# ==========================================================
# AGGREGATE VACCINE INTRODUCTION
# ==========================================================

log("Aggregating Vaccine Introduction...")

intro_agg = (
    intro
    .groupby(
        ["iso_3_code", "countryname", "who_region", "year"],
        as_index=False
    )
    .agg(
        vaccines_introduced=("description", "nunique")
    )
)

intro_agg.rename(
    columns={
        "iso_3_code": "code",
        "countryname": "name"
    },
    inplace=True
)

print(intro_agg.head())
print("\nIntroduction Aggregated Shape:", intro_agg.shape)


# ==========================================================
# AGGREGATE VACCINE SCHEDULE
# ==========================================================

log("Aggregating Vaccine Schedule...")

schedule_agg = (
    schedule
    .groupby(["iso_3_code", "countryname"], as_index=False)
    .agg(
        scheduled_vaccines=("vaccinecode", "nunique"),
        schedule_rounds=("schedulerounds", "mean")
    )
)

schedule_agg.rename(
    columns={
        "iso_3_code": "code",
        "countryname": "name"
    },
    inplace=True
)

print(schedule_agg.head())

print("\nSchedule Aggregated Shape:", schedule_agg.shape)

# ==========================================================
# MERGE DATASETS
# ==========================================================

log("Creating Master Analytics Dataset...")

# Start with coverage as the base
master = coverage_agg.copy()

# Merge incidence
master = master.merge(
    incidence_agg,
    on=["code", "name", "year"],
    how="left"
)

# Merge reported cases
master = master.merge(
    cases_agg,
    on=["code", "name", "year"],
    how="left"
)

# Merge resource allocation (country-level)
master = master.merge(
    resource[
        [
            "code",
            "name",
            "risk_score",
            "Priority",
            "coverage_norm",
            "incidence_norm",
            "cases_norm"
        ]
    ],
    on=["code", "name"],
    how="left"
)

# Merge vaccine introduction
master = master.merge(
    intro_agg,
    on=["code", "name", "year"],
    how="left"
)

# Merge vaccine schedule (country-level)
master = master.merge(
    schedule_agg,
    on=["code", "name"],
    how="left"
)

master["year"] = pd.to_numeric(master["year"], errors="coerce").astype("Int64")

master["who_region"] = master["who_region"].fillna(master["code"].map(region_lookup_by_code))
master["who_region"] = master["who_region"].fillna(master["name"].map(region_lookup_by_name))
master["who_region"] = master["who_region"].fillna("Unknown")

print(master.head())

print("\nMaster Dataset Shape:", master.shape)

# ==========================================================
# HANDLE MISSING VALUES
# ==========================================================

log("Handling Missing Values...")

numeric_columns = [
    "avg_incidence",
    "max_incidence",
    "disease_count",
    "total_cases",
    "average_cases",
    "vaccines_introduced",
    "scheduled_vaccines",
    "schedule_rounds"
]

for col in numeric_columns:
    if col in master.columns:
        master[col] = master[col].fillna(0)

master["Priority"] = master["Priority"].fillna("Unknown")
master["who_region"] = master["who_region"].fillna("Unknown")

print(master.isnull().sum())


# ==========================================================
# CREATE DASHBOARD COLUMNS
# ==========================================================

log("Creating Dashboard Columns...")

master["coverage_status"] = np.where(
    master["avg_coverage"] >= 90,
    "High Coverage",
    np.where(
        master["avg_coverage"] >= 70,
        "Medium Coverage",
        "Low Coverage"
    )
)

master["case_severity"] = np.where(
    master["total_cases"] >= 1000,
    "High",
    np.where(
        master["total_cases"] >= 100,
        "Medium",
        "Low"
    )
)

master["health_index"] = (
    master["avg_coverage"].fillna(0) * 0.6
    + (100 - master["avg_incidence"].fillna(0)) * 0.4
)

master = master[
    [
        "code",
        "name",
        "year",
        "who_region",
        "avg_coverage",
        "total_doses",
        "target_population",
        "vaccine_count",
        "avg_incidence",
        "max_incidence",
        "disease_count",
        "total_cases",
        "average_cases",
        "risk_score",
        "Priority",
        "coverage_norm",
        "incidence_norm",
        "cases_norm",
        "vaccines_introduced",
        "scheduled_vaccines",
        "schedule_rounds",
        "coverage_status",
        "case_severity",
        "health_index",
    ]
]

# ==========================================================
# FINAL VALIDATION
# ==========================================================

log("Final Dataset Validation")

print("\nRows :", master.shape[0])
print("Columns :", master.shape[1])

print("\nDuplicate Rows :", master.duplicated().sum())

print("\nMissing Values")

print(master.isnull().sum())

# ==========================================================
# EXPORT MASTER DATASET
# ==========================================================

output_file = OUTPUT_DIR / "Master_Analytics.csv"

master.to_csv(output_file, index=False)

country_summary = (
    master.groupby(["code", "name", "who_region"], as_index=False)
    .agg(
        avg_coverage=("avg_coverage", "mean"),
        total_cases=("total_cases", "sum"),
        avg_incidence=("avg_incidence", "mean"),
        risk_score=("risk_score", "mean"),
        health_index=("health_index", "mean"),
        priority=("Priority", "first")
    )
)

# Remove aggregate groups and ensure country names are unique for Power BI
remove_names = [
    "Global",
    "African Region",
    "Region of the Americas",
    "European Region",
    "Eastern Mediterranean Region",
    "South-East Asia Region",
    "Western Pacific Region",
    "High income",
    "Upper middle income",
    "Lower middle income",
    "Low income"
]

country_summary = country_summary[~country_summary["name"].isin(remove_names)]
country_summary = country_summary.drop_duplicates(subset=["name"])

country_summary.to_csv(OUTPUT_DIR / "Country_Summary.csv", index=False)

who_summary = (
    master.groupby("who_region", as_index=False)
    .agg(
        countries=("name", "nunique"),
        avg_coverage=("avg_coverage", "mean"),
        total_cases=("total_cases", "sum"),
        avg_risk=("risk_score", "mean"),
        health_index=("health_index", "mean")
    )
)

who_summary.to_csv(OUTPUT_DIR / "WHO_Region_Summary.csv", index=False)

year_summary = (
    master.groupby("year", as_index=False)
    .agg(
        avg_coverage=("avg_coverage", "mean"),
        total_cases=("total_cases", "sum"),
        avg_incidence=("avg_incidence", "mean")
    )
)

year_summary.to_csv(OUTPUT_DIR / "Year_Summary.csv", index=False)

log("Export Completed")

print(f"Saved to:\n{output_file}")
print("Also exported summary tables to:")
print(OUTPUT_DIR / "Country_Summary.csv")
print(OUTPUT_DIR / "WHO_Region_Summary.csv")
print(OUTPUT_DIR / "Year_Summary.csv")

