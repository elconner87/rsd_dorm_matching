"""
Combine the 11 results files, compare RSD with the lottery, check the
results against theory, and make the plot. Run after the array job finishes:
    python analyze.py

Written by Claude, reviewed and adapted by Eleanor Conner.
"""
import csv
import glob
import statistics

import matplotlib
matplotlib.use("Agg")              # save the plot to a file; no screen needed
import matplotlib.pyplot as plt

N = 1000                           # students per market (same as rsd.py)

# 1. Read every results/alpha_*.csv file and group the rows by alpha
by_alpha = {}                      # {alpha: [row, row, ...]}
for path in glob.glob("results/alpha_*.csv"):
    with open(path) as f:
        for row in csv.DictReader(f):
            by_alpha.setdefault(float(row["alpha"]), []).append(row)

# 2. Table: mean and standard deviation across markets for each alpha
alphas = sorted(by_alpha)
rsd_means, lottery_means = [], []
print("alpha  markets  RSD avg rank (sd)  lottery avg rank (sd)  RSD % top choice")
for a in alphas:
    rows = by_alpha[a]
    rsd = [float(r["rsd_avg_rank"]) for r in rows]
    lot = [float(r["lottery_avg_rank"]) for r in rows]
    top = [float(r["rsd_pct_top_choice"]) for r in rows]
    rsd_means.append(statistics.mean(rsd))
    lottery_means.append(statistics.mean(lot))
    print(f"{a:5.1f} {len(rows):8d} {statistics.mean(rsd):10.2f} ({statistics.stdev(rsd):5.2f})"
          f" {statistics.mean(lot):13.2f} ({statistics.stdev(lot):5.2f}) {statistics.mean(top):15.1f}")

# 3. Validation: compare with the theoretical values
lottery_theory = (N + 1) / 2
rsd_theory_alpha0 = (N + 1) / N * sum(1 / k for k in range(2, N + 2))
print(f"\nLottery, all alphas: simulated {statistics.mean(lottery_means):.2f}, theory {lottery_theory:.2f}")
print(f"RSD, alpha = 0:      simulated {rsd_means[0]:.2f}, theory {rsd_theory_alpha0:.2f}")
print(f"RSD, alpha = 1:      simulated {rsd_means[-1]:.2f}, theory {lottery_theory:.2f}")

# 4. Plot: average rank of the room each student gets, RSD vs lottery
plt.plot(alphas, lottery_means, "s--", label="Lottery")
plt.plot(alphas, rsd_means, "o-", label="Random Serial Dictatorship")
plt.xlabel("Preference similarity (alpha)")
plt.ylabel("Average rank of assigned room (1 = top choice)")
plt.title(f"Dorm assignment: {N} students, {len(by_alpha[alphas[0]])} markets per alpha")
plt.legend()
plt.grid(alpha=0.3)
plt.savefig("results/avg_rank_vs_alpha.png", dpi=150)
print("\nSaved results/avg_rank_vs_alpha.png")
