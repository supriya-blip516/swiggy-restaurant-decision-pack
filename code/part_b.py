import sys
sys.path.insert(0, ".")

from pathlib import Path
from helpers import fmt, welch_test
from part_a import clean_data

# Project folder
PROJECT_DIR = Path(__file__).resolve().parents[1]
OUTPUT_DIR = PROJECT_DIR / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)


def run_part_b():

    # Reuse cleaned Tier-1 data from Part A
    df, part_a_results = clean_data()

    # --------------------------------
    # B.1 CUISINE TABLE
    # --------------------------------

    cuisine_table = (
        df.groupby("cuisine")
        .agg(
            restaurants=("restaurant_id", "count"),
            total_orders=("monthly_orders", "sum"),
            mean_orders=("monthly_orders", "mean"),
            mean_rating=("rating", "mean")
        )
        .reset_index()
        .sort_values("total_orders", ascending=False)
    )

    cuisine_table["restaurants"] = cuisine_table["restaurants"].astype(int)
    cuisine_table["total_orders"] = cuisine_table["total_orders"].astype(int)

    cuisine_table.to_csv(
        OUTPUT_DIR / "part_b_cuisine_table.csv",
        index=False,
        float_format="%.4f"
    )

    # --------------------------------
    # B.1 PRICE TIER TABLE
    # --------------------------------

    tier_table = (
        df.groupby("price_tier")
        .agg(
            restaurants=("restaurant_id", "count"),
            total_orders=("monthly_orders", "sum"),
            mean_orders=("monthly_orders", "mean")
        )
        .reset_index()
        .sort_values("mean_orders", ascending=False)
    )

    tier_table["restaurants"] = tier_table["restaurants"].astype(int)
    tier_table["total_orders"] = tier_table["total_orders"].astype(int)

    tier_table.to_csv(
        OUTPUT_DIR / "part_b_tier_table.csv",
        index=False,
        float_format="%.4f"
    )

    # --------------------------------
    # B.1 CUISINE + PRICE TIER TABLE
    # --------------------------------

    df["cell"] = df["cuisine"] + " | " + df["price_tier"]

    cell_table = (
        df.groupby("cell")
        .agg(
            restaurants=("restaurant_id", "count"),
            mean_orders=("monthly_orders", "mean")
        )
        .reset_index()
    )

    cell_table = cell_table[
        cell_table["restaurants"] >= 10
    ].sort_values("mean_orders", ascending=False)

    cell_table["restaurants"] = cell_table["restaurants"].astype(int)

    cell_table.to_csv(
        OUTPUT_DIR / "part_b_cell_table.csv",
        index=False,
        float_format="%.4f"
    )

    # --------------------------------
    # B.1 SUMMARY RESULTS
    # --------------------------------

    cuisine_by_mean = cuisine_table.sort_values(
        "mean_orders", ascending=False
    )

    tier_by_mean = tier_table.sort_values(
        "mean_orders", ascending=False
    )

    best_cell_row = cell_table.iloc[0]

    results = {
        "top_cuisine_by_total_orders": cuisine_table.iloc[0]["cuisine"],
        "top_cuisine_total_orders": int(cuisine_table.iloc[0]["total_orders"]),
        "top_cuisine_by_mean_orders": cuisine_by_mean.iloc[0]["cuisine"],
        "top_cuisine_mean_orders": cuisine_by_mean.iloc[0]["mean_orders"],
        "top_price_tier_by_mean_orders": tier_by_mean.iloc[0]["price_tier"],
        "mean_orders_Budget": df.loc[df["price_tier"] == "Budget", "monthly_orders"].mean(),
        "mean_orders_Mid": df.loc[df["price_tier"] == "Mid", "monthly_orders"].mean(),
        "mean_orders_Premium": df.loc[df["price_tier"] == "Premium", "monthly_orders"].mean(),
        "mean_orders_Luxe": df.loc[df["price_tier"] == "Luxe", "monthly_orders"].mean(),
        "cells_with_10_or_more": len(cell_table),
        "best_cell": best_cell_row["cell"],
        "best_cell_mean_orders": best_cell_row["mean_orders"]
    }

    # --------------------------------
    # B.2 WELCH STATISTICAL TESTS
    # --------------------------------

    alpha = 0.05

    # Test 1: Premium vs Mid
    a1 = df.loc[
        df["price_tier"] == "Premium", "monthly_orders"
    ]

    b1 = df.loc[
        df["price_tier"] == "Mid", "monthly_orders"
    ]

    mean_a, mean_b, t, dof, p = welch_test(a1, b1)

    results.update({
        "test1_mean_a": mean_a,
        "test1_mean_b": mean_b,
        "test1_t": t,
        "test1_df": dof,
        "test1_p_one_tail": p,
        "test1_reject_h0": "yes" if p < alpha else "no"
    })

    # Test 2: Pizza vs Mughlai
    a2 = df.loc[
        df["cuisine"] == "Pizza", "monthly_orders"
    ]

    b2 = df.loc[
        df["cuisine"] == "Mughlai", "monthly_orders"
    ]

    mean_a, mean_b, t, dof, p = welch_test(a2, b2)

    results.update({
        "test2_mean_a": mean_a,
        "test2_mean_b": mean_b,
        "test2_t": t,
        "test2_df": dof,
        "test2_p_one_tail": p,
        "test2_reject_h0": "yes" if p < alpha else "no"
    })

    # --------------------------------
    # SAVE RESULTS
    # --------------------------------

    with open(OUTPUT_DIR / "part_b_results.txt", "w") as file:
        for key, value in results.items():
            file.write(f"{key} = {fmt(value)}\n")

    print("Part B analysis completed successfully!")

    print("\nPart B results:")
    for key, value in results.items():
        print(f"{key} = {fmt(value)}")

    print("\nCreated CSV files:")
    print("part_b_cuisine_table.csv")
    print("part_b_tier_table.csv")
    print("part_b_cell_table.csv")


if __name__ == "__main__":
    run_part_b()
