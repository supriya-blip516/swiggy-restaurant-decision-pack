# Swiggy Restaurant Catalog Decision Pack

## Project Overview

This project analyses a synthetic Swiggy restaurant catalog to identify cuisine-level investment opportunities. It evaluates restaurant demand, customer ratings, price tiers, and catalog headroom to support category investment decisions.

The dataset is synthetic and generated using the provided `generate_data.py` script. It does not represent actual Swiggy business performance.

## Project Structure

- `generate_data.py` — Generates the synthetic restaurant dataset.
- `helpers.py` — Contains reusable data cleaning and statistical functions.
- `code/part_a.py` — Data quality checks, cleaning, and KPI analysis.
- `code/part_b.py` — Cuisine, price-tier, and statistical analysis.
- `code/part_c.py` — Cuisine investment scoring and sensitivity analysis.
- `outputs/` — Results, tables, and dataset fingerprint.
- `docs/` — KPI definitions, findings, chart specification, and executive memo.
- `agent/` — AI agent specification, grounding pack, test runs, and verification.

## How to Run

Run the following commands from the project root directory, in this exact order:

    python3 generate_data.py
    python3 code/part_a.py
    python3 code/part_b.py
    python3 code/part_c.py

Install the required packages using:

    pip install -r requirements.txt

## Dataset Fingerprint

The generated dataset was verified against the project brief.

    restaurants_raw.csv rows = 1665
    sum of monthly_orders = 538485
    sum of price_for_two = 800700

## Pinned Data Cleaning Rules

1. Exact duplicate rows are removed, keeping the first occurrence, to avoid double-counting restaurants.
2. Missing and impossible values and distinct city and cuisine spellings are counted before standardisation to document data quality.
3. City and cuisine spellings are standardised, and `is_chain` values are normalised to 1 or 0 for consistent grouping.
4. Impossible ratings above 5, prices above 3000, and negative monthly orders are replaced with medians calculated from the deduplicated all-city dataset before replacement.
5. Blank ratings are filled using the mean of nonblank ratings after the impossible ratings have been replaced.
6. Analysis is restricted to the eight Tier-1 cities specified in the project brief.
7. Price tiers are assigned as Budget below 300, Mid from 300 to 599, Premium from 600 to 999, and Luxe at 1000 or above.

## Key Findings

- North Indian has the highest total monthly orders.
- Biryani has the highest mean monthly orders.
- Mid-priced restaurants have the highest mean monthly orders among price tiers.
- Biryani, South Indian, and Mughlai are the three leading cuisines under the base investment scoring model.
- Biryani is the only cuisine that remains in the top three under all four tested scoring scenarios.

Refer to `outputs/` and `docs/` for detailed results and supporting analysis.

## AI Assistance Disclosure

An AI assistant helped explain the workflow, draft and debug Python code, and prepare documentation. The project files were reviewed and executed in Google Colab, and the reported outputs were checked against the project requirements.
