# KPI tree: Swiggy Tier-1 restaurant catalog

## North Star
**Monthly orders across Tier-1 listings** = `total_monthly_orders` = **480255** (outputs/part_a_results.txt).
Owner: Head of Category (Restaurant Catalog).

The North Star is the number of listed restaurants times the average orders per restaurant:
`tier1_rows × mean_monthly_orders` = 1257 × 382.0644 = 480254.95, which rounds to 480255. The tiny difference is only rounding of the printed 4-decimal factor.

## Influencing metrics (they move the North Star)

| Metric | Formula / column | Value | Owner | How it moves the North Star |
|---|---|---|---|---|
| Listed restaurants | `tier1_rows` | 1257 | Restaurant Onboarding Manager | More active listings give more places to take orders, so the total rises when listings rise at the same average. |
| Average orders per restaurant | `mean_monthly_orders` | 382.0644 | Growth and Demand Manager | Raising demand per listing (visibility, offers) lifts every restaurant's orders and so the total. |
| Mid-tier share of listings | `tier_Mid / tier1_rows` = 582 / 1257 | 0.4630 | Category Manager (Cuisine and Pricing) | Mid-tier listings have the highest mean orders (mean_orders_Mid = 433.1409, outputs/part_b_results.txt), so a larger Mid share lifts the average. |
| Mean orders in Premium tier | `mean_orders_Premium` | 325.3695 | Category Manager (Cuisine and Pricing) | Premium restaurants sell less per listing than Mid, so adding Premium listings pulls the average down. |

## Guardrails (must not be harmed while pushing the North Star)

| Guardrail | Formula | Current value | Owner | How pushing the North Star could damage it |
|---|---|---|---|---|
| Customer rating | `mean_rating_clean` | 4.0872 | Customer Experience (Quality) Lead | Onboarding many low-quality restaurants just to add listings would pull the average rating down. |
| Chain share | `chain_restaurants / tier1_rows` = 245 / 1257 | 0.1949 | Partnerships Manager | Chasing volume through big chains can crowd out independent restaurants and reduce variety. |
| Blank-rating share | `blank_rating / rows_after_dedupe` = 109 / 1620 (all cities) | 0.0673 | Merchant Data Operations Lead | Fast onboarding without rating checks leaves more listings with no rating, which weakens every quality metric. |
| Duplicate-row share | `duplicate_rows / raw_rows` = 45 / 1665 | 0.0270 | Merchant Data Operations Lead | Bulk uploads to grow listings can add copies, inflating restaurant counts and orders. |

## Descriptive, predictive or prescriptive?
This tree is **descriptive**: it describes what happened in one monthly snapshot. Part C adds a **prescriptive** step, because it scores the cuisines and recommends the three that deserve more investment.
