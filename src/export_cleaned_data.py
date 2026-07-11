from pathlib import Path

import numpy as np
import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_DATA_DIR = PROJECT_ROOT / "data" / "raw"
CLEANED_DATA_DIR = PROJECT_ROOT / "data" / "cleaned"

DATASETS = {
    "coverage": RAW_DATA_DIR / "coverage-data.xlsx",
    "incidence": RAW_DATA_DIR / "incidence-rate-data.xlsx",
    "reported_cases": RAW_DATA_DIR / "reported-cases-data.xlsx",
    "vaccine_intro": RAW_DATA_DIR / "vaccine-introduction-data.xlsx",
    "vaccine_schedule": RAW_DATA_DIR / "vaccine-schedule-data.xlsx",
}


def clean_dataset(df):
    df = df.copy()

    df.columns = (
        df.columns.str.strip()
        .str.lower()
        .str.replace(" ", "_")
        .str.replace("-", "_")
    )

    object_columns = df.select_dtypes(include="object").columns
    for col in object_columns:
        df[col] = df[col].str.strip()

    sentinel_values = [-3333, -9999, -8888, -222288203]
    df.replace(sentinel_values, np.nan, inplace=True)

    if "year" in df.columns:
        df["year"] = pd.to_numeric(df["year"], errors="coerce").astype("Int64")

    if "code" in df.columns:
        df["code"] = df["code"].astype(str).str.upper()

    if "iso_3_code" in df.columns:
        df["iso_3_code"] = df["iso_3_code"].astype(str).str.upper()

    numeric_columns = [
        "target_number",
        "doses",
        "coverage",
        "incidence_rate",
        "cases",
    ]
    for col in numeric_columns:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    df.drop_duplicates(inplace=True)

    return df


def main():
    CLEANED_DATA_DIR.mkdir(parents=True, exist_ok=True)

    for name, path in DATASETS.items():
        print(f"Cleaning {name} from {path.name}...")
        df = pd.read_excel(path)
        cleaned = clean_dataset(df)

        csv_path = CLEANED_DATA_DIR / f"{name}_cleaned.csv"

        cleaned.to_csv(csv_path, index=False)

        print(
            f"  saved {cleaned.shape[0]} rows x {cleaned.shape[1]} columns "
            f"to {csv_path.name}"
        )


if __name__ == "__main__":
    main()
