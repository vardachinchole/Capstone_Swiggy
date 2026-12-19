# Data dictionary: restaurants_raw.csv (9 columns)

Counts below are from outputs/part_a_results.txt (after dropping the 45 duplicate rows, before any replacement), except the is_chain count, which is computed in code/part_a.py.

| table | column | meaning | unit or allowed values | owning team | data-quality risk |
|---|---|---|---|---|---|
| restaurants_raw | restaurant_id | Listing number of the restaurant | whole number, one per listing | Merchant Data Operations | The 45 exact duplicate rows repeat the same id, so counting ids without dropping duplicates overstates the listings. |
| restaurants_raw | restaurant_name | Name of the restaurant | text | Restaurant Onboarding | The name ends with the listing number, so it cannot show that two different listings belong to the same brand; chain status is only available through is_chain. |
| restaurants_raw | city | City of the listing | 12 cities after cleaning (8 Tier-1, 4 Tier-2) | Restaurant Onboarding | Spelled inconsistently: 24 distinct spellings before cleaning (case, spaces, Bangalore, Bombay, Calcutta, Madras, New Delhi) against 12 real cities after cleaning. |
| restaurants_raw | cuisine | Main cuisine of the restaurant | 12 cuisines after cleaning | Category Management | Spelled inconsistently: 21 distinct spellings before cleaning (case, hyphens, trailing spaces, Fastfood) against 12 cuisines after cleaning. |
| restaurants_raw | price_for_two | Typical price for two people | INR, whole number | Category Management | 13 values above INR 3000 (an extra zero typed) were replaced by the valid median, INR 370, because they would wrongly push restaurants into the Luxe tier. |
| restaurants_raw | rating | Average customer rating | 0 to 5, one decimal | Customer Experience | 109 blank ratings (filled with the observed mean 4.0911) and 14 impossible values above 5 (typed without the decimal point, replaced by the valid median 4.1000). |
| restaurants_raw | rating_count | Number of ratings behind the rating | whole number | Customer Experience | A rating built on only a few ratings is noisy, and this column is not used to weight the rating, so small-sample ratings count as much as well-rated ones. |
| restaurants_raw | monthly_orders | Orders received in one month | whole number, zero or more | Growth and Demand | 13 negative order counts (sign error) were replaced by the valid median, 278; left in, they would reduce the cuisine and tier totals. |
| restaurants_raw | is_chain | Whether the restaurant belongs to a chain | Yes or No (cleaned to 1 or 0) | Partnerships | 89 de-duplicated rows are written as something other than exactly Yes or No (yes, Y, no, N), which would split the chain count if not standardised. |
