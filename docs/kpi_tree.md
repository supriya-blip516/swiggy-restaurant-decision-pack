# KPI Tree — Monthly Orders Across Tier-1 Listings

## 1. North Star Metric

**North Star: Monthly orders across Tier-1 listings (`total_monthly_orders`)**

Owner: Category Management Team

Current value: **480,255 monthly orders**

Formula:

`total_monthly_orders = tier1_rows × mean_monthly_orders`

`= 1,257 × 382.0644 = 480,254.9508 ≈ 480,255`

The small difference is due to rounding the average monthly orders to four decimal places.

## 2. Influencing Metrics

- **Number of Tier-1 restaurants**
  - Formula: Count of cleaned Tier-1 restaurant rows (`tier1_rows`)
  - Current value: 1,257 restaurants
  - Owner: Restaurant Onboarding Team
  - Impact: Increasing the number of quality restaurant listings can increase total monthly orders, provided the new listings attract orders.

- **Average monthly orders per restaurant**
  - Formula: `total_monthly_orders / tier1_rows`
  - Current value: 382.0644 orders per restaurant
  - Owner: Category Management Team
  - Impact: Improving the average order volume per restaurant increases the North Star even when the number of listings remains unchanged.

- **Restaurant chain count**
  - Formula: Count of Tier-1 restaurants where `is_chain = 1` (`chain_restaurants`)
  - Current value: 245 restaurants
  - Owner: Restaurant Partnerships Team
  - Impact: Effective chain partnerships may increase order availability and demand, contributing to total orders.

## 3. Guardrail Metrics

- **Average clean restaurant rating**
  - Formula: Mean of cleaned Tier-1 `rating` values (`mean_rating_clean`)
  - Current value: 4.0872 out of 5
  - Owner: Restaurant Quality Team
  - Risk: Pushing order volume through rapid onboarding without quality checks could reduce customer satisfaction and average ratings.

- **Chain restaurant share**
  - Formula: `chain_restaurants / tier1_rows × 100`
  - Calculation: `245 / 1,257 × 100`
  - Current value: 19.49%
  - Owner: Restaurant Partnerships Team
  - Risk: Focusing too heavily on chain restaurants could reduce independent restaurant diversity in the catalog.

- **Blank-rating share**
  - Formula: `blank_rating / rows_after_dedupe × 100`
  - Calculation: `109 / 1,620 × 100`
  - Current value: 6.73%
  - Owner: Catalog Data Quality Team
  - Risk: Increasing listings without collecting customer ratings could increase the proportion of restaurants with missing ratings.

## 4. KPI Tree Classification

This KPI tree is **descriptive** because it explains the current state of monthly orders and the metrics associated with it using the cleaned historical dataset.

Part C adds a decision-making layer by scoring the twelve cuisines using demand per restaurant, customer rating and catalog crowding, then testing whether the top-three recommendations remain stable when scoring weights change.
