# Verification log

Replies checked: agent/run_1.md (guided) and agent/baseline_run.md.

## Claims checked (from the guided reply)

| # | Claim (from the guided reply) | Checked against (file and value) | Verdict |
|---|---|---|---|
| 1 | Biryani is first with a score of 0.8050 | outputs/part_c_results.txt: pick_1 = Biryani, pick_1_score = 0.8050 | supported |
| 2 | Biryani has the highest mean orders per restaurant, 590.3534 | outputs/part_b_results.txt: top_cuisine_by_mean_orders = Biryani, top_cuisine_mean_orders = 590.3534 | supported |
| 3 | Biryani is the only cuisine in the top three under all four weight sets | outputs/part_c_results.txt: stable_in_all_four = Biryani, count_stable_in_all_four = 1 | supported |
| 4 | South Indian (0.3730) appears in the top three under the demand-focused weights | outputs/part_c_results.txt: pick_2_score = 0.3730; top3_demand = Biryani; North Indian; South Indian | supported |
| 5 | Mughlai (0.2326) appears in the top three under the headroom-focused weights | outputs/part_c_results.txt: pick_3_score = 0.2326; top3_headroom = Biryani; Mughlai; Bakery | supported |
| 6 | Third place exceeds fourth place, Desserts (0.2063), by only 0.0263 | outputs/part_c_scores.csv: Mughlai 0.2326, Desserts 0.2063; 0.2326 - 0.2063 = 0.0263 | supported |

## Defects found (across both replies)
1. **Baseline: wrong cuisines and invented numbers.** The baseline reply recommended Korean, hyper-regional Indian and Mexican cuisines, none of which is among the 12 cuisines in my data (outputs/part_b_cuisine_table.csv), and quoted figures such as a 17x growth index, 4.7 million orders and 16 million orders that appear in none of my output files. It also gave "8/10" confidence with no test behind it.
2. **Guided reply: a source cited but not used.** The guided replies list outputs/part_a_results.txt under Sources, but no number from that file appears in either reply, so the citation is padding and the reader cannot trace a claim to it.
3. **Guided reply: fragility understated.** Both guided replies say South Indian appears in the top three under "demand-focused and base weights" and Mughlai under "headroom-focused weights", but neither says that South Indian drops out under the quality and headroom sets (top3_quality = Desserts; Bakery; Biryani, top3_headroom = Biryani; Mughlai; Bakery) or that Mughlai drops out under the demand and quality sets, so the reader may think the conditional picks are firmer than they are.
4. **Guided reply 2: a label that is not in the grounding pack.** Reply 2 gives Biryani the confidence label "High", but the grounding pack only says Biryani is stable (count = 1); it defines no "High" confidence level.

## Baseline versus guided (three sentences)
The grounding pack changed the answer from an outside-information story about Korean and Mexican food into a recommendation of Biryani, South Indian and Mughlai that uses my exact scores, the stability result and the 0.0263 gap, with "cause unknown" in the caveat. It did not stop the assistant from padding its sources, from leaving out which weight sets drop each conditional pick, or from adding a "High" label that the pack never defined. I still had to check every number against outputs/part_c_results.txt, outputs/part_c_scores.csv and outputs/part_b_results.txt myself, because the assistant's wording is only as reliable as my files.
