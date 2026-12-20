
# Verification Log — Baseline and Guided Agent Runs

## 1. Purpose

The purpose of this verification is to check whether the guided assistant's recommendations and numerical claims are supported by the project's verified outputs. The baseline response is also reviewed for unsupported or conflicting claims.

## 2. Guided response claim verification

| No. | Claim in guided response | Project file checked | Verified project value | Verdict |
|---:|---|---|---|---|
| 1 | Biryani has a base investment score of 0.8050. | outputs/part_c_results.txt | pick_1 = Biryani; pick_1_score = 0.8050 | supported |
| 2 | South Indian has a base investment score of 0.3730. | outputs/part_c_results.txt | pick_2 = South Indian; pick_2_score = 0.3730 | supported |
| 3 | Mughlai has a base investment score of 0.2326. | outputs/part_c_results.txt | pick_3 = Mughlai; pick_3_score = 0.2326 | supported |
| 4 | Biryani is the only stable recommendation across all four scoring approaches. | outputs/part_c_results.txt | stable_in_all_four = Biryani; count_stable_in_all_four = 1 | supported |
| 5 | The third-to-fourth score gap is 0.0263. | outputs/part_c_scores.csv | Mughlai = 0.2326; Desserts = 0.2063; difference = 0.0263 | supported |
| 6 | Biryani has mean monthly orders of 590.35 and 116 restaurants. | outputs/part_b_cuisine_table.csv | mean_orders = 590.3534; restaurants = 116 | supported |
| 7 | South Indian has a mean rating of 4.1838. | outputs/part_b_cuisine_table.csv | mean_rating = 4.1838 | supported |
| 8 | Mughlai has the highest mean rating among the three recommended cuisines and the smallest restaurant count. | outputs/part_b_cuisine_table.csv | Rating = 4.2032; restaurant count = 75, compared with 116 and 122 for the other two | supported |

## 3. Defects identified in the baseline response

### Defect 1 — Unsupported external order figures

The baseline response claimed:
- Korean cuisine had 4.7 million orders.
- Mexican cuisine had 16 million orders.

These figures are not present in the permitted project outputs or grounding pack. They could not be verified against the project's evidence.

Verdict: unsupported.

### Defect 2 — Recommendation not supported by the project's base ranking

The baseline initially recommended Korean, Japanese and regional Indian cuisines. It later presented Korean, Vietnamese and hyper-regional Indian cuisines as its three investment bets.

The project's verified base top three are Biryani, South Indian and Mughlai, with scores of 0.8050, 0.3730 and 0.2326 respectively. The baseline recommendations do not match the project's calculated ranking.

Verdict: contradicted by the project's base-ranking results.

### Additional observation

The baseline assigned confidence percentages such as 85% and 80%, but the project outputs do not contain statistical confidence probabilities for cuisine investment decisions. These percentages are subjective and are not verified project measurements.

Verdict: unsupported.

## 4. Guided response review

The guided response used the supplied project figures and correctly explained the distinction between stable and conditional recommendations. It also disclosed the synthetic nature of the dataset, the single-month limitation and the absence of causal evidence.

No numerical contradiction was identified in the eight guided-response claims checked above.

## 5. Baseline versus guided comparison

The baseline response relied on external market claims and recommended cuisines that were not supported by the project's calculated investment ranking. The guided response followed the supplied grounding pack and correctly identified Biryani as the only stable recommendation, with South Indian and Mughlai as conditional opportunities. Overall, grounding improved factual consistency, traceability and alignment with the project's evidence, although the guided recommendation remains limited by the synthetic single-month dataset.
