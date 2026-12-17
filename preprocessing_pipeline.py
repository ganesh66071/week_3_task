"""
Week 3 - Beauty & Wellness Data Cleaning Pipeline
Run: python preprocessing_pipeline.py
Input: beauty_wellness_raw.csv (same folder)
Output: beauty_wellness_cleaned.csv and cleaning_log.txt

This is an educational example using synthetic data. Review domain limits before
using with a real dataset. Fit imputation/scaling parameters on training data only
when preparing a predictive model to avoid data leakage.
"""
from pathlib import Path
import logging
import numpy as np
import pandas as pd

BASE = Path(__file__).resolve().parent
INPUT = BASE / "beauty_wellness_raw.csv"
OUTPUT = BASE / "beauty_wellness_cleaned.csv"
LOG = BASE / "cleaning_log.txt"

logging.basicConfig(filename=LOG, level=logging.INFO,
                    format="%(asctime)s | %(levelname)s | %(message)s",
                    filemode="w")

def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    logging.info("Starting rows: %d", len(df))
    df = df.copy()
    before = len(df)
    df = df.drop_duplicates()
    logging.info("Exact duplicates removed: %d", before - len(df))

    # Normalize whitespace and missing-value tokens.
    text_cols = ["transaction_id", "customer_id", "gender", "skin_type",
                 "product_category", "skin_concern", "purchase_date", "city"]
    for col in text_cols:
        df[col] = df[col].astype("string").str.strip()
        df[col] = df[col].replace({"": pd.NA, "nan": pd.NA, "None": pd.NA})

    # Map known spelling/abbreviation variants to a canonical vocabulary.
    gender_map = {"female": "Female", "f": "Female", "woman": "Female",
                  "male": "Male", "m": "Male", "man": "Male", "other": "Other"}
    df["gender"] = df["gender"].str.lower().map(gender_map).fillna("Unknown")
    for col in ["skin_type", "product_category", "skin_concern", "city"]:
        df[col] = df[col].str.title()

    # Convert numeric columns safely; invalid text becomes missing.
    for col in ["age", "product_rating", "price_inr"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Domain checks: these are illustrative rules, not universal medical limits.
    df.loc[~df["age"].between(13, 100), "age"] = np.nan
    df.loc[~df["product_rating"].between(1, 5), "product_rating"] = np.nan
    df.loc[(df["price_inr"] <= 0) | (df["price_inr"] > 10000), "price_inr"] = np.nan

    # A transaction without an identifiable ID or valid purchase date is not
    # suitable for time-based transaction analysis; quarantine/drop and log it.
    df["purchase_date"] = pd.to_datetime(df["purchase_date"], errors="coerce", format="mixed", dayfirst=True)
    invalid_event_rows = df["transaction_id"].isna() | df["customer_id"].isna() | df["purchase_date"].isna()
    logging.info("Rows excluded for missing/invalid transaction identifiers/date: %d",
                 int(invalid_event_rows.sum()))
    df = df.loc[~invalid_event_rows].copy()

    # Robust median imputation for skew-prone numeric attributes.
    for col in ["age", "product_rating", "price_inr"]:
        missing_count = int(df[col].isna().sum())
        median_value = df[col].median()
        df[col] = df[col].fillna(median_value)
        logging.info("%s missing values imputed with median (%s): %d",
                     col, median_value, missing_count)

    # Preserve unknownness rather than inventing a skin profile or concern.
    for col in ["skin_type", "skin_concern", "city", "product_category"]:
        df[col] = df[col].fillna("Unknown")

    df["purchase_date"] = df["purchase_date"].dt.strftime("%Y-%m-%d")
    df["age"] = df["age"].round().astype(int)
    df["product_rating"] = df["product_rating"].round(1)
    df["price_inr"] = df["price_inr"].round(2)

    # IQR is used to FLAG unusual prices for review, not blindly delete them.
    q1, q3 = df["price_inr"].quantile([0.25, 0.75])
    iqr = q3 - q1
    lower, upper = q1 - 1.5 * iqr, q3 + 1.5 * iqr
    df["price_outlier_flag"] = (df["price_inr"] < lower) | (df["price_inr"] > upper)
    logging.info("Price IQR review bounds: %.2f to %.2f INR", lower, upper)
    logging.info("Price outlier flags: %d", int(df["price_outlier_flag"].sum()))

    # Post-cleaning assertions.
    assert df["transaction_id"].is_unique, "Transaction IDs must be unique in this sample."
    assert df["age"].between(13, 100).all()
    assert df["product_rating"].between(1, 5).all()
    assert (df["price_inr"] > 0).all()
    assert df["purchase_date"].notna().all()
    logging.info("Final rows: %d", len(df))
    return df

if __name__ == "__main__":
    raw = pd.read_csv(INPUT)
    cleaned = clean_data(raw)
    cleaned.to_csv(OUTPUT, index=False)
    print(f"Saved {len(cleaned)} cleaned rows to {OUTPUT.name}")
    print(f"Cleaning log: {LOG.name}")
