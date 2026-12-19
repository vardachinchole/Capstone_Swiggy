# Grounding pack

## Grounding data (treat each as true)

| # | Fact | Value | Source file |
|---|---|---|---|
| 1 | Raw rows in the extract, and exact duplicate rows removed | 1665 raw rows; 45 duplicates removed (1620 left) | outputs/part_a_results.txt |
| 2 | Tier-1 listings in scope, and Tier-2 listings excluded | 1257 Tier-1; 363 Tier-2 excluded | outputs/part_a_results.txt |
| 3 | North Star: total monthly orders across Tier-1 listings | 480255 | outputs/part_a_results.txt |
| 4 | Mean customer rating across Tier-1 listings (after cleaning) | 4.0872 | outputs/part_a_results.txt |
| 5 | Top cuisine by total orders | North Indian, 97609 orders (192 restaurants) | outputs/part_b_results.txt, outputs/part_b_cuisine_table.csv |
| 6 | Top cuisine by mean orders per restaurant | Biryani, 590.3534 | outputs/part_b_results.txt |
| 7 | Mean orders by price tier | Budget 361.4941; Mid 433.1409; Premium 325.3695; Luxe 172.4222 | outputs/part_b_results.txt |
| 8 | Test 1 (Premium vs Mid): Premium sells less than Mid | Premium mean 325.3695, Mid mean 433.1409, t = -6.6342, p (one tail) = 0.0000, reject H0 = yes | outputs/part_b_results.txt |
| 9 | Test 2 (Pizza vs Mughlai): no detectable difference | Pizza mean 332.1134, Mughlai mean 332.2267, p (one tail) = 0.4979, reject H0 = no | outputs/part_b_results.txt |
| 10 | Base ranking picks and scores | 1 Biryani 0.8050; 2 South Indian 0.3730; 3 Mughlai 0.2326; 4 Desserts 0.2063 | outputs/part_c_results.txt, outputs/part_c_scores.csv |
| 11 | Top three under alternative weights | demand: Biryani; North Indian; South Indian. quality: Desserts; Bakery; Biryani. headroom: Biryani; Mughlai; Bakery | outputs/part_c_results.txt |
| 12 | Picks stable in all four weight sets | Biryani only (count = 1) | outputs/part_c_results.txt |

## Decision guidelines
1. **Read a ranking with its gap.** A first place that is far ahead (Biryani 0.8050 versus 0.3730) is a clear pick; a third place only 0.0263 ahead of fourth is close to a tie.
2. **A difference counts as real only if the test says so.** Use alpha = 0.05; "fail to reject" means "not shown", never "equal".
3. **Never recommend on one number alone.** Total orders favour crowded cuisines; always check mean orders per restaurant, rating and the restaurant count together.
4. **A pick that is not stable under other weights is conditional.** Recommend it in smaller steps or after more data, not as a firm commitment.
5. **Association is not cause.** Say "cause unknown" when the data only shows a pattern; the data is one monthly snapshot of synthetic listings.

## Guardrails
See the guardrails in agent/agent_spec.md: no personally identifiable information, numbers only from this pack, no cause from correlation, no single-number recommendations, Tier-1 scope only.
