
# Swiggy Cuisine Investment Assistant — Grounding Pack

## 1. Grounding Data: Verified Project Facts

The following facts come from the synthetic Swiggy restaurant catalog project. They must be treated as the verified project evidence.

| No. | Business Fact | Verified Value | Source File |
|---:|---|---:|---|
| 1 | Raw restaurant records | 1,665 | outputs/part_a_results.txt |
| 2 | Exact duplicate rows removed | 45 | outputs/part_a_results.txt |
| 3 | Cleaned Tier-1 restaurant records | 1,257 | outputs/part_a_results.txt |
| 4 | Tier-2 records excluded | 363 | outputs/part_a_results.txt |
| 5 | Total monthly orders across Tier-1 restaurants | 480,255 | outputs/part_a_results.txt |
| 6 | Mean monthly orders per restaurant | 382.0644 | outputs/part_a_results.txt |
| 7 | North Indian: highest total monthly orders | 97,609 | outputs/part_b_results.txt |
| 8 | Biryani: highest mean monthly orders | 590.3534 | outputs/part_b_results.txt |
| 9 | Mid price tier: highest mean monthly orders | 433.1409 | outputs/part_b_results.txt |
| 10 | Best cuisine-price cell | Biryani | Mid; mean orders 627.2469 | outputs/part_b_results.txt |
| 11 | Premium mean monthly orders | 325.3695 | outputs/part_b_results.txt |
| 12 | Mid mean monthly orders | 433.1409 | outputs/part_b_results.txt |
| 13 | Premium versus Mid test | Reject H0; one-tailed p-value displayed as 0.0000 after rounding | outputs/part_b_results.txt |
| 14 | Pizza versus Mughlai test | Fail to reject H0; p-value 0.4979 | outputs/part_b_results.txt |
| 15 | Base investment pick 1 | Biryani; score 0.8050 | outputs/part_c_results.txt |
| 16 | Base investment pick 2 | South Indian; score 0.3730 | outputs/part_c_results.txt |
| 17 | Base investment pick 3 | Mughlai; score 0.2326 | outputs/part_c_results.txt |
| 18 | Stable recommendation across all four scoring approaches | Biryani; 1 stable cuisine | outputs/part_c_results.txt |
| 19 | Demand scenario top three | Biryani; North Indian; South Indian | outputs/part_c_results.txt |
| 20 | Quality scenario top three | Desserts; Bakery; Biryani | outputs/part_c_results.txt |
| 21 | Headroom scenario top three | Biryani; Mughlai; Bakery | outputs/part_c_results.txt |
| 22 | Third-to-fourth score gap | 0.0263 (0.2326 − 0.2063) | outputs/part_c_scores.csv |

### Top-three cuisine details

| Cuisine | Mean Monthly Orders | Mean Rating | Restaurants | Base Score |
|---|---:|---:|---:|---:|
| Biryani | 590.3534 | 4.1004 | 116 | 0.8050 |
| South Indian | 442.5410 | 4.1838 | 122 | 0.3730 |
| Mughlai | 332.2267 | 4.2032 | 75 | 0.2326 |

Source files: `outputs/part_b_cuisine_table.csv` and `outputs/part_c_scores.csv`.

## 2. Decision Guidelines

1. **Read rankings carefully:** Use the base investment score to establish the initial ranking. Do not use total orders alone because total orders can favour cuisines with more restaurants.

2. **Check stability:** A cuisine is stable only when it appears in the base top three and in all three alternative top-three rankings. Treat recommendations that are not stable as conditional opportunities.

3. **Interpret statistical tests correctly:** A p-value below 0.05 supports rejecting the stated null hypothesis for that test. Failing to reject a null hypothesis does not prove equality or prove that one group performs at least as well as another.

4. **Avoid overinterpreting small score gaps:** Compare the third and fourth scores before treating the third-ranked cuisine as a clear winner. A small gap suggests further validation is appropriate.

5. **Separate association from causation:** The score identifies patterns in the available data. It does not prove that investing in a cuisine will cause orders to increase.

## 3. Guardrails

1. **Privacy:** Never request or expose personally identifiable information (PII), including customer names, phone numbers, email addresses, home addresses or payment information. Use only anonymised or aggregated data.

2. **Evidence:** Use only the supplied project files and verified figures. Never invent numbers, sources or business facts.

3. **Causality:** Never describe a statistical association as proof of cause and effect.

4. **Human oversight:** Recommendations are advisory. A human category lead must approve investments, budgets and catalog changes.

5. **Data limitations:** Always disclose that the dataset is synthetic and represents a single monthly snapshot, not actual Swiggy performance or a forecast.
