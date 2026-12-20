
# Chart Specification — Swiggy Cuisine Investment Analysis

## Purpose

The dashboard will help the Swiggy category team compare cuisine demand, investment scores and customer ratings. All values are based on the project's synthetic, cleaned Tier-1 restaurant dataset.

The dashboard contains three charts. These are specifications only; the charts are not created as part of this deliverable.

---

## Chart 1 — Mean Monthly Orders by Cuisine

### Business question

Which cuisines have the highest average monthly orders per restaurant?

### Chart type and justification

Horizontal bar chart.

A bar chart is appropriate because the purpose is to compare one numerical measure across different cuisine categories.

### Axes and units

- Y-axis: Cuisine category.
- X-axis: Mean monthly orders per restaurant.
- Unit: Orders per restaurant per month.

### Zero baseline

Start the horizontal axis at zero. Orders cannot be negative, and a zero baseline allows readers to compare bar lengths without exaggerating differences.

### Colour specification

Use a colourblind-friendly categorical palette. Each cuisine may have a distinct hue. Avoid rainbow gradients. Use a consistent highlight colour for Biryani and neutral colours for other cuisines.

### Data values

Source: `outputs/part_b_cuisine_table.csv`

| Cuisine | Mean monthly orders |
|---|---:|
| North Indian | 508.3802 |
| Fast Food | 465.7677 |
| Biryani | 590.3534 |
| South Indian | 442.5410 |
| Chinese | 380.2979 |
| Pizza | 332.1134 |
| Mughlai | 332.2267 |
| Desserts | 219.3750 |
| Street Food | 282.4583 |
| Bakery | 242.1571 |
| Continental | 160.9846 |
| Healthy Bowls | 150.2679 |

---

## Chart 2 — Base Investment Score by Cuisine

### Business question

Which cuisines have the strongest investment scores under the project's base scoring approach?

### Chart type and justification

Horizontal bar chart with a zero reference line.

A bar chart is suitable for comparing numerical investment scores across cuisine categories. A zero reference line distinguishes positive scores from negative scores.

### Axes and units

- Y-axis: Cuisine category.
- X-axis: Base investment score.
- Unit: Standardised, dimensionless score.

### Zero baseline

Show zero clearly as the reference line. Positive scores extend to the right and negative scores extend to the left. Do not truncate the score range in a way that exaggerates differences.

### Colour specification

Use a colourblind-friendly diverging palette. Use one colour family for positive scores and another for negative scores, with a neutral zero reference. Avoid rainbow colours. Highlight the three base recommendations consistently.

### Data values

Source: `outputs/part_c_scores.csv`

| Cuisine | Base investment score |
|---|---:|
| Biryani | 0.8050 |
| South Indian | 0.3730 |
| Mughlai | 0.2326 |
| Desserts | 0.2063 |
| Bakery | 0.1634 |
| North Indian | 0.0914 |
| Pizza | -0.1612 |
| Healthy Bowls | -0.2448 |
| Fast Food | -0.2628 |
| Street Food | -0.2928 |
| Chinese | -0.3842 |
| Continental | -0.5259 |

---

## Chart 3 — Relationship Between Mean Orders and Mean Rating

### Business question

How do average monthly orders relate to customer ratings across cuisines?

### Chart type and justification

Bubble scatter plot.

A scatter plot is appropriate because the purpose is to examine the relationship between two numerical measures. Bubble size adds a third measure: the number of restaurants in each cuisine.

### Axes and units

- X-axis: Mean monthly orders per restaurant, measured in orders per month.
- Y-axis: Mean customer rating, measured on the project's rating scale.
- Bubble size: Number of restaurants in each cuisine.

### Zero baseline

Start the X-axis at zero because orders cannot be negative. Show the Y-axis from zero to five because this represents the full customer rating scale and avoids exaggerating small rating differences.

### Colour specification

Use a colourblind-friendly categorical palette, with cuisine categories distinguished by hue. Keep bubble colours consistent with the cuisine categories. Avoid rainbow colour scales. Use bubble size only for restaurant count, not for investment score.

### Data values

Source: `outputs/part_b_cuisine_table.csv`

| Cuisine | Mean monthly orders | Mean rating | Restaurants |
|---|---:|---:|---:|
| North Indian | 508.3802 | 4.0635 | 192 |
| Fast Food | 465.7677 | 3.8124 | 155 |
| Biryani | 590.3534 | 4.1004 | 116 |
| South Indian | 442.5410 | 4.1838 | 122 |
| Chinese | 380.2979 | 3.8902 | 141 |
| Pizza | 332.1134 | 4.0125 | 97 |
| Mughlai | 332.2267 | 4.2032 | 75 |
| Desserts | 219.3750 | 4.5202 | 96 |
| Street Food | 282.4583 | 3.9636 | 72 |
| Bakery | 242.1571 | 4.3551 | 70 |
| Continental | 160.9846 | 4.0751 | 65 |
| Healthy Bowls | 150.2679 | 4.2581 | 56 |

The scatter plot shows association only. It must not be interpreted as evidence that higher ratings cause higher orders.

---

## Dashboard Layout and Interaction

Use a tiled dashboard layout with three clearly separated chart panels.

- Place the mean monthly orders chart in the top-left panel.
- Place the base investment score chart in the top-right panel.
- Place the demand-versus-rating bubble scatter plot across the lower section.

The base investment score chart should be the primary decision chart because it directly supports the cuisine investment ranking.

The cuisine category should act as a shared filter for all three charts. When a reader selects one or more cuisines, the other charts should update to show the selected categories only.

The reader should have access to a cuisine filter and a clear option to reset the selection and view all 12 cuisines.

The dashboard should display the dataset limitation: synthetic data representing a single monthly snapshot, not actual Swiggy performance or a forecast.
