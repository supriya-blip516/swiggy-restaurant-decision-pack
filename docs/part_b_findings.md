# Part B — Restaurant Catalog Analysis Findings

## 1. Cuisine Performance

North Indian has the highest total monthly orders, with **97,609 orders**.

Biryani has the highest average monthly orders per restaurant, at **590.3534 orders**.

These results differ because total orders depend on both the number of restaurants and the orders received by each restaurant. Average orders measure performance per restaurant, regardless of how many restaurants offer that cuisine.

## 2. Price-Tier Performance

The **Mid** price tier has the highest average monthly orders, at **433.1409 orders per restaurant**.

Average monthly orders by price tier:

| Price Tier | Average Monthly Orders |
|---|---:|
| Budget | 361.4941 |
| Mid | 433.1409 |
| Premium | 325.3695 |
| Luxe | 172.4222 |

The best cuisine-price combination is **Biryani | Mid**, with an average of **627.2469 monthly orders per restaurant**.

There are 26 cuisine-price combinations with at least 10 restaurants.

## 3. Hypothesis Test 1 — Premium vs Mid

**Business question:** Do Premium restaurants receive fewer monthly orders on average than Mid restaurants?

- Null hypothesis (H0): Mean monthly orders for Premium restaurants are greater than or equal to those for Mid restaurants.
- Alternative hypothesis (H1): Mean monthly orders for Premium restaurants are lower than those for Mid restaurants.
- Premium mean: 325.3695 orders.
- Mid mean: 433.1409 orders.
- Test statistic: -6.6342.
- Degrees of freedom: 414.6393.
- One-tailed p-value: 0.0000 (rounded to four decimal places).
- Significance level: 0.05.
- Decision: **Reject H0**, because the reported p-value is below 0.05.

The analysis provides statistically significant evidence that Premium restaurants have lower average monthly orders than Mid restaurants in this dataset.

**Type I error — business meaning:** A Type I error would mean concluding that Premium restaurants have lower average orders than Mid restaurants when, in reality, their average orders are equal to or higher. This could lead the business to reduce support or investment in Premium restaurants based on an incorrect conclusion.

## 4. Hypothesis Test 2 — Pizza vs Mughlai

**Business question:** Do Pizza restaurants receive fewer monthly orders on average than Mughlai restaurants?

- Null hypothesis (H0): Mean monthly orders for Pizza restaurants are greater than or equal to those for Mughlai restaurants.
- Alternative hypothesis (H1): Mean monthly orders for Pizza restaurants are lower than those for Mughlai restaurants.
- Pizza mean: 332.1134 orders.
- Mughlai mean: 332.2267 orders.
- Test statistic: -0.0053.
- Degrees of freedom: 159.8311.
- One-tailed p-value: 0.4979.
- Significance level: 0.05.
- Decision: **Fail to reject H0**, because the p-value is greater than 0.05.

There is insufficient statistical evidence to conclude that Pizza restaurants have lower average monthly orders than Mughlai restaurants.

Failing to reject H0 does not prove that the two cuisines have equal average orders. It also does not prove that Pizza performs at least as well as Mughlai.

**Type II error — business meaning:** A Type II error would mean failing to identify a real situation in which Pizza restaurants have lower average monthly orders than Mughlai restaurants. The business might then overlook an actual performance gap and miss an opportunity to improve the Pizza category.

## 5. Lurking Variable and Correlation vs Causation

One possible lurking variable is **restaurant location or city-level demand**.

Some price tiers or cuisines may be more common in cities or neighbourhoods with higher customer demand. This could influence monthly orders independently of the restaurant's price tier.

Therefore, the observed relationship between price tier and monthly orders does not establish that price tier causes differences in orders. Other factors should be considered before making pricing or catalog decisions.

## 6. Business Takeaway

The analysis identifies North Indian as the leading cuisine by total orders, Biryani as the leading cuisine by average orders per restaurant, and Mid as the leading price tier by average orders.

The Biryani | Mid combination is the strongest-performing cell among those with at least 10 restaurants.

These findings can guide further investigation and catalog planning. They should not be treated as proof that changing a restaurant's cuisine or price tier will cause its orders to increase.
