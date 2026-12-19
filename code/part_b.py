import sys
sys.path.insert(0, ".")

import pandas as pd
from helpers import fmt, welch_test
from part_a import build_clean

TIERS = ["Budget", "Mid", "Premium", "Luxe"]


def build_tables(df):
    """Cuisine, tier and cell tables (one groupby key at a time)."""
    g = df.groupby("cuisine")
    cuisine = pd.DataFrame({
        "restaurants": g["monthly_orders"].count(),
        "total_orders": g["monthly_orders"].sum(),
        "mean_orders": g["monthly_orders"].mean(),
        "mean_rating": g["rating"].mean(),
    }).sort_values(by="total_orders", ascending=False)

    g = df.groupby("price_tier")
    tier = pd.DataFrame({
        "restaurants": g["monthly_orders"].count(),
        "total_orders": g["monthly_orders"].sum(),
        "mean_orders": g["monthly_orders"].mean(),
    }).sort_values(by="mean_orders", ascending=False)

    df = df.copy()
    df["cell"] = df["cuisine"] + " | " + df["price_tier"]
    g = df.groupby("cell")
    cell = pd.DataFrame({
        "restaurants": g["monthly_orders"].count(),
        "mean_orders": g["monthly_orders"].mean(),
    })
    cell = cell[cell["restaurants"] >= 10].sort_values(by="mean_orders", ascending=False)
    return cuisine, tier, cell


if __name__ == "__main__":
    df, s = build_clean()
    cuisine, tier, cell = build_tables(df)

    cuisine.to_csv("outputs/part_b_cuisine_table.csv", index_label="cuisine", float_format="%.4f")
    tier.to_csv("outputs/part_b_tier_table.csv", index_label="price_tier", float_format="%.4f")
    cell.to_csv("outputs/part_b_cell_table.csv", index_label="cell", float_format="%.4f")

    by_mean = cuisine.sort_values(by="mean_orders", ascending=False)
    out = {}
    out["top_cuisine_by_total_orders"] = cuisine.index[0]
    out["top_cuisine_total_orders"] = int(cuisine["total_orders"].iloc[0])
    out["top_cuisine_by_mean_orders"] = by_mean.index[0]
    out["top_cuisine_mean_orders"] = float(by_mean["mean_orders"].iloc[0])
    out["top_price_tier_by_mean_orders"] = tier.index[0]
    for t in TIERS:
        out["mean_orders_" + t] = float(tier.loc[t, "mean_orders"])
    out["cells_with_10_or_more"] = len(cell)
    out["best_cell"] = cell.index[0]
    out["best_cell_mean_orders"] = float(cell["mean_orders"].iloc[0])

    # Test 1: Premium vs Mid ; Test 2: Pizza vs Mughlai
    pairs = {
        1: (df.loc[df["price_tier"] == "Premium", "monthly_orders"],
            df.loc[df["price_tier"] == "Mid", "monthly_orders"]),
        2: (df.loc[df["cuisine"] == "Pizza", "monthly_orders"],
            df.loc[df["cuisine"] == "Mughlai", "monthly_orders"]),
    }
    for n, (a, b) in pairs.items():
        ma, mb, t, dof, p = welch_test(a, b)
        out[f"test{n}_mean_a"] = float(ma)
        out[f"test{n}_mean_b"] = float(mb)
        out[f"test{n}_t"] = float(t)
        out[f"test{n}_df"] = float(dof)
        out[f"test{n}_p_one_tail"] = float(p)
        out[f"test{n}_reject_h0"] = bool(p < 0.05)

    with open("outputs/part_b_results.txt", "w") as f:
        for k, v in out.items():
            f.write(f"{k} = {fmt(v)}\n")
            
