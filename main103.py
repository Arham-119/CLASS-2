import numpy as np

print("=" * 55)
print("     INDIA vs AUSTRALIA - ODI SERIES ANALYSER")
print("=" * 55)

# -- MATCH DATA ---------------------------
# 10 ODI match scores (runs scored per match)
india_scores    = np.array([287, 312, 198, 345, 367, 389, 223, 301, 278, 334])
australia_scores = np.array([265, 334, 201, 298, 289, 367, 245, 278, 301, 312])
match_labels    = [f"Match {i}" for i in range(1, 11)]

print("\n 📋 RAW SCORECARD")
print(f"{'Match':>10} {'India':>8} {'Australia'} {'Winner':>10}")
print("-" * 42)
for i in range(len(india_scores)):
    winner = "IN India" if india_scores[i] > australia_scores[i] else "AU Australia"
    print(f"{match_labels[i]:<10} {india_scores[i]:>8} {australia_scores[i]:>12} {winner:>10}")

# INDIA STATS
print("\n📊 INDIA - PERFORMANCE STATS")
print("-" * 35)
print(f"    Average Score   : {np.mean(india_scores):.1f}")
print(f"    Highest Score   : {np.max(india_scores)}    (Match{np.argmax(india_scores)+1})")
print(f"    Lowest Score    : {np.min(india_scores)}    (Match{np.argmin(india_scores)+1})")
print(f"    Std Deviation   : {np.std(india_scores):.1f} (consistency measure)")
print(f"    Total Runs  : {np.sum(india_scores)}")

# top 3 scores using sort + reverse slice
india_top3_scores = np.sort(india_scores)[::-1][:3]
india_top3_idx  = np.argsort(india_scores)[::-1][:3]
print(f"\n  🏆 Top 3 Scores : {india_top3_scores}")
print(f"    🏆 n Matches    : {[f'Match {i+1}' for i in india_top3_idx]}")

# AUSTRALIA STATS
print("\n📊 AUSTRALIA - PERFORMANCE STATS")
print("-" * 35)
print(f"    Average Score   : {np.mean(australia_scores):.1f}")
print(f"    Highest Score   : {np.max(australia_scores)}")  ("Match {np.argmin(australia_scores)+1}")
print(f"    Lowest Score    : {np.min(australia_scores)}")