# Data Dictionary — Swiggy Restaurant Catalog

Source table: `restaurants_raw.csv`

The raw dataset contains 9 columns and 1,665 rows. After removing 45 exact duplicate rows, 1,620 rows remain for data-quality assessment.

| Table | Column | Meaning | Unit or allowed values | Owning team | Data-quality risk |
|---|---|---|---|---|---|
| restaurants_raw | restaurant_id | Unique identifier assigned to a restaurant listing | Restaurant ID; identifier | Catalog Operations Team | Duplicate records can cause the same listing to be counted more than once. |
| restaurants_raw | restaurant_name | Name of the restaurant | Text | Catalog Operations Team | Inconsistent naming or spelling can make restaurant identification and matching difficult. |
| restaurants_raw | city | City where the restaurant operates | City name; standardised text | Geographic Operations Team | Inconsistent city spellings were found: 24 distinct nonblank spellings before standardisation, reduced to 12 after standardisation. |
| restaurants_raw | cuisine | Cuisine category offered by the restaurant | Cuisine name; standardised text | Category Management Team | Inconsistent cuisine spellings were found: 21 distinct nonblank spellings before standardisation, reduced to 12 after standardisation. |
| restaurants_raw | price_for_two | Approximate dining cost for two people | INR | Pricing and Catalog Team | 13 impossible values above INR 3,000 were found and replaced using the median of valid values. |
| restaurants_raw | rating | Customer rating of the restaurant | 0 to 5 | Restaurant Quality Team | 109 blank ratings and 14 impossible ratings above 5 were found. Impossible ratings were replaced with the valid median and blank ratings with the observed mean. |
| restaurants_raw | rating_count | Number of customer ratings received | Count of ratings | Customer Insights Team | Missing, zero or unusually high counts could affect interpretation of rating reliability. |
| restaurants_raw | monthly_orders | Number of orders received by the restaurant per month | Orders per month | Category Analytics Team | 13 negative order values were found and replaced using the median of valid values. |
| restaurants_raw | is_chain | Indicates whether a restaurant belongs to a chain | Yes or No | Restaurant Partnerships Team | 89 de-duplicated rows contained values other than exactly `Yes` or `No`, including inconsistent representations. These were standardised to 1 or 0. |

## Data-quality assessment notes

- Exact duplicate rows were removed, keeping the first occurrence.
- City and cuisine names were standardised before analysis.
- Impossible price, rating and order values were replaced using medians calculated from valid values.
- Blank ratings were filled using the observed mean rating.
- These corrections make the dataset more consistent for subsequent analysis, but do not guarantee that every source value is accurate.
