import sys
sys.path.insert(0, ".")

from pathlib import Path
from helpers import load_csv, drop_exact_duplicates, count_distinct, fmt

import pandas as pd

PROJECT_DIR = Path("/content")


def standardise_city(value):
    if pd.isna(value):
        return value

    value = str(value).strip().lower()

    synonyms = {
        "bangalore": "Bengaluru",
        "new delhi": "Delhi",
        "bombay": "Mumbai",
        "calcutta": "Kolkata",
        "madras": "Chennai"
    }

    return synonyms.get(value, value.title())


def standardise_cuisine(value):
    if pd.isna(value):
        return value

    value = str(value).strip().lower().replace("-", " ")

    if value == "fastfood":
        value = "fast food"

    return value.title()


def standardise_chain(value):
    if pd.isna(value):
        return 0

    value = str(value).strip().lower()

    if value in ["yes", "y"]:
        return 1

    return 0


def clean_data():
    # Load raw data
    raw_df = load_csv(PROJECT_DIR / "data" / "restaurants_raw.csv")
    raw_rows = len(raw_df)

    # Step 1: Remove exact duplicates
    df = drop_exact_duplicates(raw_df).copy()
    rows_after_dedupe = len(df)
    duplicate_rows = raw_rows - rows_after_dedupe

    # Step 2: Count defects before replacement
    blank_rating = int(df["rating"].isna().sum())
    impossible_rating = int((df["rating"] > 5).sum())
    impossible_price = int((df["price_for_two"] > 3000).sum())
    negative_orders = int((df["monthly_orders"] < 0).sum())

    distinct_city_spellings_before = count_distinct(df["city"])
    distinct_cuisine_spellings_before = count_distinct(df["cuisine"])

    # Step 3: Standardise text
    df["city"] = df["city"].map(standardise_city)
    df["cuisine"] = df["cuisine"].map(standardise_cuisine)
    df["is_chain"] = df["is_chain"].map(standardise_chain)

    distinct_city_after = count_distinct(df["city"])
    distinct_cuisine_after = count_distinct(df["cuisine"])

    # Step 4: Calculate valid medians before replacing anything
    median_valid_rating = df.loc[df["rating"] <= 5, "rating"].median()
    median_valid_price = df.loc[
        df["price_for_two"] <= 3000, "price_for_two"
    ].median()
    median_valid_orders = df.loc[
        df["monthly_orders"] >= 0, "monthly_orders"
    ].median()

    # Replace impossible values
    df.loc[df["rating"] > 5, "rating"] = median_valid_rating
    df.loc[df["price_for_two"] > 3000, "price_for_two"] = median_valid_price
    df.loc[df["monthly_orders"] < 0, "monthly_orders"] = median_valid_orders

    # Step 5: Fill blank ratings with the observed mean
    mean_rating_observed = df["rating"].mean()
    df["rating"] = df["rating"].fillna(mean_rating_observed)

    # Step 6: Keep only Tier-1 cities
    tier1_cities = [
        "Mumbai", "Delhi", "Bengaluru", "Hyderabad",
        "Chennai", "Kolkata", "Pune", "Ahmedabad"
    ]

    tier1_df = df[df["city"].isin(tier1_cities)].copy()

    tier1_rows = len(tier1_df)
    tier2_rows_excluded = len(df) - tier1_rows

    # Step 7: Create price tiers
    def assign_price_tier(price):
        if price < 300:
            return "Budget"
        elif price < 600:
            return "Mid"
        elif price < 1000:
            return "Premium"
        else:
            return "Luxe"

    tier1_df["price_tier"] = tier1_df["price_for_two"].map(
        assign_price_tier
    )

    # Final Tier-1 metrics
    chain_restaurants = int((tier1_df["is_chain"] == 1).sum())

    tier_counts = tier1_df["price_tier"].value_counts()

    tier_Budget = int(tier_counts.get("Budget", 0))
    tier_Mid = int(tier_counts.get("Mid", 0))
    tier_Premium = int(tier_counts.get("Premium", 0))
    tier_Luxe = int(tier_counts.get("Luxe", 0))

    total_monthly_orders = tier1_df["monthly_orders"].sum()
    mean_monthly_orders = tier1_df["monthly_orders"].mean()
    mean_rating_clean = tier1_df["rating"].mean()

    results = {
        "raw_rows": raw_rows,
        "duplicate_rows": duplicate_rows,
        "rows_after_dedupe": rows_after_dedupe,
        "blank_rating": blank_rating,
        "impossible_rating": impossible_rating,
        "impossible_price": impossible_price,
        "negative_orders": negative_orders,
        "distinct_city_spellings_before": distinct_city_spellings_before,
        "distinct_cuisine_spellings_before": distinct_cuisine_spellings_before,
        "distinct_city_after": distinct_city_after,
        "distinct_cuisine_after": distinct_cuisine_after,
        "median_valid_rating": median_valid_rating,
        "median_valid_price": median_valid_price,
        "median_valid_orders": median_valid_orders,
        "mean_rating_observed": mean_rating_observed,
        "tier1_rows": tier1_rows,
        "tier2_rows_excluded": tier2_rows_excluded,
        "chain_restaurants": chain_restaurants,
        "tier_Budget": tier_Budget,
        "tier_Mid": tier_Mid,
        "tier_Premium": tier_Premium,
        "tier_Luxe": tier_Luxe,
        "total_monthly_orders": total_monthly_orders,
        "mean_monthly_orders": mean_monthly_orders,
        "mean_rating_clean": mean_rating_clean
    }

    return tier1_df, results


if __name__ == "__main__":
    cleaned_df, results = clean_data()

    output_dir = PROJECT_DIR / "outputs"
    output_dir.mkdir(exist_ok=True)

    with open(output_dir / "part_a_results.txt", "w") as file:
        for key, value in results.items():
            file.write(f"{key} = {fmt(value)}\n")

    print("Part A cleaning completed successfully!")
    print("Cleaned Tier-1 rows:", len(cleaned_df))
    print("\nPart A results:")
    for key, value in results.items():
        print(f"{key} = {fmt(value)}")
