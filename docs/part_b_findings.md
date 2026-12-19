# Part B findings

All numbers come from outputs/part_b_results.txt and the three outputs/part_b_*_table.csv files (Tier-1 listings only).

**(a) Total orders versus orders per restaurant.** North Indian is first by total orders (97609 orders, 192 restaurants). Biryani is first by mean orders per restaurant (590.3534). The two differ because total orders = restaurants × mean orders: North Indian has many restaurants (192) at a mean of 508.3802, while Biryani has fewer (116) but each one sells more. Total orders reward a cuisine for being crowded; the mean does not.

**(b) Price tier and best cell.** The Mid tier leads with a mean of 433.1409 orders per restaurant, ahead of Budget (361.4941), Premium (325.3695) and Luxe (172.4222). Of the 26 cuisine-and-price cells with at least 10 restaurants, the best is Biryani | Mid with a mean of 627.2469 orders (81 restaurants).

**(c) Test 1: "premium restaurants are where the volume is".**
- H0: mean orders of Premium restaurants ≥ mean orders of Mid-tier restaurants.
- H1: Premium restaurants receive fewer orders on average than Mid-tier ones.
- Alpha = 0.05 (one-tailed Welch test).
- Premium mean 325.3695, Mid mean 433.1409, t = -6.6342, df = 414.6393, p (one tail) = 0.0000, so p < 0.05 and I **reject H0**. The data supports the view that Premium restaurants receive fewer orders than Mid-tier ones; it does not support the manager's claim.
- A Type I error here would mean concluding that Premium restaurants sell less when they really sell the same or more, and so shifting catalog effort away from Premium restaurants that were in fact performing.

**(d) Test 2: "Pizza and Mughlai are equally popular".** Pizza mean 332.1134, Mughlai mean 332.2267, t = -0.0053, df = 159.8311, p (one tail) = 0.4979, so p > 0.05 and I **fail to reject H0**. This is not proof that Pizza does at least as well as Mughlai, and not proof that the two are equal: failing to reject only means this one month of data did not show a difference big enough to detect; a real difference could exist that a sample of 97 Pizza and 75 Mughlai restaurants is too small to see. (The test is also one-tailed, so it only looks for Pizza being lower.) A Type II error here would mean missing a real gap between the two cuisines and treating them as equal when investing.

**(e) Lurking variable.** Cuisine mix could explain the price-tier pattern without price causing it: the Mid tier holds many Biryani and North Indian restaurants (81 and 121 restaurants in the cell table), which are high-volume cuisines, while Premium holds more Healthy Bowls and Continental restaurants, which sell less. The data shows correlation, not causation.
