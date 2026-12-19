import sys
sys.path.insert(0, ".")

import pandas as pd
from helpers import fmt
from part_a import build_clean
from part_b import build_tables

WEIGHT_SETS = {
    "demand":   (0.70, 0.20, -0.10),
    "quality":  (0.30, 0.50, -0.20),
    "headroom": (0.40, 0.20, -0.40),
}


def zscore(col):
    return (col - col.mean()) / col.std()


def score_table(cuisine, weights):
    w_orders, w_rating, w_rest = weights
    t = pd.DataFrame({
        "z_mean_orders": zscore(cuisine["mean_orders"]),
        "z_mean_rating": zscore(cuisine["mean_rating"]),
        "z_restaurants": zscore(cuisine["restaurants"]),
    })
    t["score"] = w_orders * t["z_mean_orders"] + w_rating * t["z_mean_rating"] + w_rest * t["z_restaurants"]
    return t.sort_values(by="score", ascending=False)


if __name__ == "__main__":
    df, s = build_clean()
    cuisine, tier, cell = build_tables(df)   # full-precision table, in memory

    base = score_table(cuisine, (0.50, 0.30, -0.20))
    base.to_csv("outputs/part_c_scores.csv", index_label="cuisine", float_format="%.4f")
    picks = list(base.index[:3])

    tops = {}
    for name, w in WEIGHT_SETS.items():
        tops[name] = list(score_table(cuisine, w).index[:3])

    stable = [p for p in picks if all(p in tops[n] for n in WEIGHT_SETS)]

    out = {}
    for i in range(3):
        out[f"pick_{i+1}"] = picks[i]
    for i in range(3):
        out[f"pick_{i+1}_score"] = float(base["score"].iloc[i])
    for name in WEIGHT_SETS:
        out[f"top3_{name}"] = "; ".join(tops[name])
    out["stable_in_all_four"] = "; ".join(stable) if stable else "none"
    out["count_stable_in_all_four"] = len(stable)

    with open("outputs/part_c_results.txt", "w") as f:
        for k, v in out.items():
            f.write(f"{k} = {fmt(v)}\n")
