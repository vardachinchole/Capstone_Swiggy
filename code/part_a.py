import sys
sys.path.insert(0, ".")

from helpers import load_csv, drop_exact_duplicates, count_distinct, fmt

TIER1 = ["Mumbai", "Delhi", "Bengaluru", "Hyderabad", "Chennai", "Kolkata", "Pune", "Ahmedabad"]
CITY_SYNONYMS = {"bangalore": "Bengaluru", "new delhi": "Delhi", "bombay": "Mumbai",
                 "calcutta": "Kolkata", "madras": "Chennai"}


def clean_city(x):
    x = str(x).strip().lower()
    if x in CITY_SYNONYMS:
        return CITY_SYNONYMS[x]
    return x.title()


def clean_cuisine(x):
    x = str(x).strip().lower().replace("-", " ")
    if x == "fastfood":
        x = "fast food"
    return x.title()


def clean_chain(x):
    x = str(x).strip().lower()
    return 1 if x in ("yes", "y") else 0


def price_tier(p):
    if p < 300:
        return "Budget"
    if p < 600:
        return "Mid"
    if p < 1000:
        return "Premium"
    return "Luxe"


def build_clean():
    """Run all pinned cleaning rules in order. Returns (tier1_table, stats_dict)."""
    s = {}
    raw = load_csv("data/restaurants_raw.csv")
    s["raw_rows"] = len(raw)
    s["fingerprint"] = [
        f"restaurants_raw.csv rows = {len(raw)}",
        f"sum of monthly_orders = {raw['monthly_orders'].sum()}",
        f"sum of price_for_two = {raw['price_for_two'].sum()}",
    ]

    # 1. duplicates
    df = drop_exact_duplicates(raw).copy()
    s["rows_after_dedupe"] = len(df)
    s["duplicate_rows"] = s["raw_rows"] - s["rows_after_dedupe"]

    # 2. count defects (after dedupe, before any replacement)
    s["blank_rating"] = int(df["rating"].isna().sum())
    s["impossible_rating"] = int((df["rating"] > 5).sum())
    s["impossible_price"] = int((df["price_for_two"] > 3000).sum())
    s["negative_orders"] = int((df["monthly_orders"] < 0).sum())
    s["distinct_city_spellings_before"] = count_distinct(df["city"])
    s["distinct_cuisine_spellings_before"] = count_distinct(df["cuisine"])
    chain_clean = df["is_chain"].isin(["Yes", "No"])
    s["is_chain_nonstandard"] = int((~chain_clean).sum())

    # 3. standardise text
    df["city"] = df["city"].map(clean_city)
    df["cuisine"] = df["cuisine"].map(clean_cuisine)
    df["is_chain"] = df["is_chain"].map(clean_chain)
    s["distinct_city_after"] = count_distinct(df["city"])
    s["distinct_cuisine_after"] = count_distinct(df["cuisine"])

    # 4. impossible values -> median of valid values (all medians computed BEFORE replacing)
    med_rating = float(df.loc[df["rating"] <= 5, "rating"].median())
    med_price = float(df.loc[df["price_for_two"] <= 3000, "price_for_two"].median())
    med_orders = float(df.loc[df["monthly_orders"] >= 0, "monthly_orders"].median())
    s["median_valid_rating"] = med_rating
    s["median_valid_price"] = med_price
    s["median_valid_orders"] = med_orders
    df.loc[df["rating"] > 5, "rating"] = med_rating
    df.loc[df["price_for_two"] > 3000, "price_for_two"] = med_price
    df.loc[df["monthly_orders"] < 0, "monthly_orders"] = med_orders

    # 5. blank ratings -> mean of non-blank ratings (computed after step 4, before filling)
    mean_obs = float(df["rating"].mean())
    s["mean_rating_observed"] = mean_obs
    df["rating"] = df["rating"].fillna(mean_obs)

    # 6. scope: Tier-1 only
    in_scope = df["city"].isin(TIER1)
    s["tier1_rows"] = int(in_scope.sum())
    s["tier2_rows_excluded"] = int((~in_scope).sum())
    df = df[in_scope].copy()

    # 7. price tier
    df["price_tier"] = df["price_for_two"].map(price_tier)
    s["chain_restaurants"] = int(df["is_chain"].sum())
    for t in ["Budget", "Mid", "Premium", "Luxe"]:
        s["tier_" + t] = int((df["price_tier"] == t).sum())
    s["total_monthly_orders"] = float(df["monthly_orders"].sum())
    s["mean_monthly_orders"] = float(df["monthly_orders"].mean())
    s["mean_rating_clean"] = float(df["rating"].mean())
    return df, s


KEYS = ["raw_rows", "duplicate_rows", "rows_after_dedupe", "blank_rating", "impossible_rating",
        "impossible_price", "negative_orders", "distinct_city_spellings_before",
        "distinct_cuisine_spellings_before", "distinct_city_after", "distinct_cuisine_after",
        "median_valid_rating", "median_valid_price", "median_valid_orders", "mean_rating_observed",
        "tier1_rows", "tier2_rows_excluded", "chain_restaurants", "tier_Budget", "tier_Mid",
        "tier_Premium", "tier_Luxe", "total_monthly_orders", "mean_monthly_orders", "mean_rating_clean"]


if __name__ == "__main__":
    df, s = build_clean()
    with open("outputs/fingerprint.txt", "w") as f:
        f.write("\n".join(s["fingerprint"]) + "\n")
    with open("outputs/part_a_results.txt", "w") as f:
        for k in KEYS:
            v = s[k]
            if k == "total_monthly_orders":
                v = int(v)
            f.write(f"{k} = {fmt(v)}\n")
    print("\n".join(s["fingerprint"]))
    print("is_chain values not exactly Yes/No (for data dictionary):", s["is_chain_nonstandard"])