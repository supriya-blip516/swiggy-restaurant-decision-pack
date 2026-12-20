
# Part C — Cuisine Investment Recommendations

## 1. Recommended Cuisines

The base investment score combines demand, customer rating and catalog headroom. The three highest-scoring cuisines are:

| Rank | Cuisine | Mean Monthly Orders | Mean Rating | Restaurants | Investment Score |
|---:|---|---:|---:|---:|---:|
| 1 | Biryani | 590.3534 | 4.1004 | 116 | 0.8050 |
| 2 | South Indian | 442.5410 | 4.1838 | 122 | 0.3730 |
| 3 | Mughlai | 332.2267 | 4.2032 | 75 | 0.2326 |

**Biryani** is the strongest recommendation under the base scoring model. It has the highest average monthly orders per restaurant among the recommended cuisines and remains the top choice under every alternative weighting scenario.

**South Indian** ranks second in the base model, supported by strong average orders and customer ratings.

**Mughlai** ranks third. Its relatively small restaurant count provides catalog headroom, although its average monthly orders are lower than those of the other two recommendations.

## 2. Stability of Recommendations

The top-three cuisines under the alternative weighting scenarios are:

| Scenario | Weights (Orders, Rating, Restaurants) | Top Three |
|---|---|---|
| Base | (0.50, 0.30, -0.20) | Biryani; South Indian; Mughlai |
| Demand | (0.70, 0.20, -0.10) | Biryani; North Indian; South Indian |
| Quality | (0.30, 0.50, -0.20) | Desserts; Bakery; Biryani |
| Headroom | (0.40, 0.20, -0.40) | Biryani; Mughlai; Bakery |

Only **Biryani** appears in the top three under all four scoring approaches. Therefore, it is the only stable recommendation.

**South Indian and Mughlai are unstable picks** because their rankings change when the scoring weights change. The business should treat them as conditional opportunities and validate demand, customer preferences and local market conditions before committing significant catalog investment.

## 3. Gap Between Third and Fourth Place

- Third-ranked cuisine: Mughlai — score **0.2326**
- Fourth-ranked cuisine: Desserts — score **0.2063**

Score gap:

`0.2326 - 0.2063 = 0.0263`

The gap is relatively small. This means Mughlai does not have a large scoring advantage over Desserts. The business should consider both cuisines for further evaluation rather than treating the third-place recommendation as a clearly separated winner.

## 4. Business Caveats and Data Limitations

The investment score is a decision-support measure based on observed associations between monthly orders, ratings and restaurant counts. It does not prove that increasing investment in a cuisine will cause its orders to increase. Correlation does not establish causation.

The dataset represents a single monthly snapshot of restaurant listings. It does not show seasonal patterns, changes in customer preferences, repeat ordering, restaurant profitability or future demand.

Before making major investment decisions, the business should validate these recommendations using additional months of data, city-level demand, restaurant-level performance and profitability information.

## 5. Final Business Recommendation

Prioritise **Biryani** for further catalog expansion because it is the only stable top-three recommendation across all tested weighting scenarios.

Evaluate **South Indian and Mughlai** as conditional opportunities. Compare them with alternatives such as Desserts and Bakery, particularly when business priorities shift toward quality or catalog headroom.

Use the investment scores to guide further investigation, not as a guarantee of future order growth.
