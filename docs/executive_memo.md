**To:** Category Lead, Swiggy  |  **From:** Junior Analyst, Category Team  |  **Subject:** Which three cuisines to back next

**Problem.** The category team must choose three cuisines for more catalog investment in the eight Tier-1 cities. These listings take 480255 orders a month across 1257 restaurants. Ranking by total orders would favour cuisines that simply have many restaurants.

**Challenge.** The extract was not clean: we removed 45 duplicate rows, standardised 24 city and 21 cuisine spellings, replaced 40 impossible values, filled 109 blank ratings and excluded 363 Tier-2 rows. The statistical caution is that one month of listings shows association, not cause. Premium restaurants sell fewer orders than Mid-tier ones (325.3695 against 433.1409; p = 0.0000), cause unknown. Pizza and Mughlai look equal (332.1134 against 332.2267), but a test that finds no difference does not prove they are equal.

**Resolution.** We recommend Biryani, South Indian and Mughlai. Biryani leads on orders per restaurant (590.3534 a month; score 0.8050) and is the only pick that stays in the top three under all four weight sets. South Indian (0.3730) and Mughlai (0.2326) are conditional: each reaches the top three under only one alternative weight set. Desserts trails Mughlai by only 0.0263. The caveat that could change this is that the data is a single monthly snapshot, so a second month could reorder the second and third places.

**Next step:** the Restaurant Onboarding Manager should commit to Biryani now and re-run the score on a second month of data by 29 January 2027 before funding South Indian and Mughlai.
