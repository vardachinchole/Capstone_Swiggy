# Chart specification (three charts; not drawn or submitted)

## Chart 1: Investment score by cuisine
- **Question it answers:** Which cuisines score highest for more catalog investment, and by how much?
- **Chart type and rule:** Horizontal bar chart, sorted by score. Rule: **comparison** across categories.
- **Axes and units:** y-axis = cuisine (12 categories); x-axis = investment score (z-score units, no currency, no percentage).
- **Baseline:** Zero. A bar's length must be in proportion to its value, otherwise the lie factor (size of the effect shown divided by size of the effect in the data) rises above 1 and the gap between a score of 0.8050 and 0.2326 would be exaggerated. The score has negative values, so the zero line is drawn as a clear vertical axis.
- **Colour:** One hue for all bars (blue from the colour-blind-friendly Okabe-Ito palette); the top three bars use a stronger saturation of the same hue to show they are the picks. No rainbow.
- **Table of values (from outputs/part_c_scores.csv):**

| cuisine | score |
|---|---|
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

## Chart 2: Mean orders per restaurant by price tier
- **Question it answers:** Which price tier gets the most orders per restaurant?
- **Chart type and rule:** Vertical bar chart. Rule: **comparison** across ordered categories.
- **Axes and units:** x-axis = price tier in order (Budget, Mid, Premium, Luxe); y-axis = mean monthly orders per restaurant (orders).
- **Baseline:** Zero. Starting the axis above zero would make Luxe (172.4222) look tiny next to Mid (433.1409) and exaggerate the difference.
- **Colour:** Saturation shows ordered price: one hue (orange from the
