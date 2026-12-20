
import sys
sys.path.insert(0, ".")

from pathlib import Path
from helpers import fmt
from part_a import clean_data

PROJECT_DIR = Path(__file__).resolve().parents[1]
OUTPUT_DIR = PROJECT_DIR / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)


def run_part_c():

    # Load the full-precision cleaned data from Part A
    df, part_a_results = clean_data()

    # Create the cuisine-level table using full-precision values
    cuisine_table = (
        df.groupby("cuisine")
        .agg(
            restaurants=("restaurant_id", "count"),
            total_orders=("monthly_orders", "sum"),
            mean_orders=("monthly_orders", "mean"),
            mean_rating=("rating", "mean")
        )
        .reset_index()
    )

    # Calculate z-scores using pandas mean() and std()
    cuisine_table["z_mean_orders"] = (
        cuisine_table["mean_orders"] - cuisine_table["mean_orders"].mean()
    ) / cuisine_table["mean_orders"].std()

    cuisine_table["z_mean_rating"] = (
        cuisine_table["mean_rating"] - cuisine_table["mean_rating"].mean()
    ) / cuisine_table["mean_rating"].std()

    cuisine_table["z_restaurants"] = (
        cuisine_table["restaurants"] - cuisine_table["restaurants"].mean()
    ) / cuisine_table["restaurants"].std()

    # Base investment score
    cuisine_table["score"] = (
        0.50 * cuisine_table["z_mean_orders"]
        + 0.30 * cuisine_table["z_mean_rating"]
        - 0.20 * cuisine_table["z_restaurants"]
    )

    # Sort by score, highest first
    scores = cuisine_table.sort_values(
        "score", ascending=False
    ).reset_index(drop=True)

    # Save the required score table
    output_columns = [
        "cuisine",
        "z_mean_orders",
        "z_mean_rating",
        "z_restaurants",
        "score"
    ]

    scores[output_columns].to_csv(
        OUTPUT_DIR / "part_c_scores.csv",
        index=False,
        float_format="%.4f"
    )

    # Get the base top three
    base_top3 = scores.head(3)["cuisine"].tolist()

    # Alternative weight combinations
    weight_sets = {
        "demand": (0.70, 0.20, -0.10),
        "quality": (0.30, 0.50, -0.20),
        "headroom": (0.40, 0.20, -0.40)
    }

    alternative_top3 = {}

    for name, (w_orders, w_rating, w_restaurants) in weight_sets.items():

        temp = cuisine_table.copy()

        temp["alternative_score"] = (
            w_orders * temp["z_mean_orders"]
            + w_rating * temp["z_mean_rating"]
            + w_restaurants * temp["z_restaurants"]
        )

        alternative_top3[name] = (
            temp.sort_values("alternative_score", ascending=False)
            .head(3)["cuisine"]
            .tolist()
        )

    # A cuisine is stable only if it appears in all four top-three lists
    stable_picks = [
        cuisine for cuisine in base_top3
        if all(cuisine in picks for picks in alternative_top3.values())
    ]

    # Required results in exact order
    results = {
        "pick_1": scores.iloc[0]["cuisine"],
        "pick_2": scores.iloc[1]["cuisine"],
        "pick_3": scores.iloc[2]["cuisine"],
        "pick_1_score": scores.iloc[0]["score"],
        "pick_2_score": scores.iloc[1]["score"],
        "pick_3_score": scores.iloc[2]["score"],
        "top3_demand": "; ".join(alternative_top3["demand"]),
        "top3_quality": "; ".join(alternative_top3["quality"]),
        "top3_headroom": "; ".join(alternative_top3["headroom"]),
        "stable_in_all_four": "; ".join(stable_picks) if stable_picks else "none",
        "count_stable_in_all_four": len(stable_picks)
    }

    # Save results
    with open(OUTPUT_DIR / "part_c_results.txt", "w") as file:
        for key, value in results.items():
            file.write(f"{key} = {fmt(value)}\n")

    print("Part C analysis completed successfully!")
    print("\nPart C results:")

    for key, value in results.items():
        print(f"{key} = {fmt(value)}")

    print("\nTop three cuisines:")
    print(scores[[
        "cuisine",
        "mean_orders",
        "mean_rating",
        "restaurants",
        "score"
    ]].head(3).to_string(index=False))

    print("\nCreated files:")
    print("part_c_scores.csv")
    print("part_c_results.txt")


if __name__ == "__main__":
    run_part_c()
