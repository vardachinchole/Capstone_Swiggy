# Part C findings: recommendation for the category lead

All numbers come from outputs/part_c_scores.csv, outputs/part_c_results.txt and outputs/part_b_cuisine_table.csv.

**(a) Recommended cuisines for more catalog investment (base score = 0.50 × z_mean_orders + 0.30 × z_mean_rating − 0.20 × z_restaurants):**

| Rank | Cuisine | mean_orders | mean_rating | restaurants | score |
|---|---|---|---|---|---|
| 1 | Biryani | 590.3534 | 4.1004 | 116 | 0.8050 |
| 2 | South Indian | 442.5410 | 4.1838 | 122 | 0.3730 |
| 3 | Mughlai | 332.2267 | 4.2032 | 75 | 0.2326 |

**(b) Stability under three alternative weight sets.** The top three are: demand = Biryani; North Indian; South Indian. quality = Desserts; Bakery; Biryani. headroom = Biryani; Mughlai; Bakery. Only **Biryani** is stable (in the base top three and in all three alternative top threes; count_stable_in_all_four = 1). South Indian is in the top three only under the demand weights, and Mughlai only under the headroom weights, so both are **not stable**. I would treat South Indian and Mughlai as conditional picks: invest in Biryani first, and fund the other two in smaller steps or after a second month of data confirms them, because their place depends on the weights chosen.

**(c) Gap between third and fourth.** Mughlai (third, 0.2326) is only 0.0263 ahead of Desserts (fourth, 0.2063), a very small gap compared with the 0.4320 gap between first and second (0.8050 − 0.3730). The third place is close to a tie, so it should be read as uncertain rather than a clear win over Desserts.

**(d) Caveats.** Correlation is not causation: a cuisine having high orders per restaurant does not show that adding more restaurants of that cuisine will raise orders, since extra restaurants may split the same demand. The data is a single monthly snapshot of listings, so seasonality and growth trends are not visible.
