import csv
import os
import sys
import time

import numpy as np

N_STUDENTS = 1000
ALPHAS = [0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0]
SEED = 2026

# the ideas on how to write RSD came from Claude but Eleanor Conner wrote the code

# Random preferences for n students over n rooms. 
# Row i = student i's ranking
def make_prefs(n: int, alpha: float, rng) -> np.ndarray:
    # rank's the rooms' quality levels, this is the same for everyone
    quality = rng.random(n)                          
    # grid of every student and their rankings
    noise = rng.random((n, n)) 
    # alpha is how much students agree/have similar rankings
    utility = alpha * quality + (1 - alpha) * noise 
    # sort rooms from highest to lowest utility
    return np.argsort(-utility, axis=1)


# Random Serial Dictatorship: students pick in 'order',
# each taking their favorite available room.
def rsd(prefs: np.ndarray, order) -> list[int]:
    n = len(prefs)
    # start by setting no rooms as assigned or taken
    taken = [False] * n
    assignment = [None] * n

    for student in order:
        # go down this student's list until a room is not taken/is available
        for room in prefs[student]:
            if not taken[room]:
                # assign
                assignment[student] = room
                taken[room] = True
                # look for next student not room
                break
    return assignment

# after room assignments, finds where their assignment is in their rankings
def ranks(prefs: np.ndarray, assignment) -> np.ndarray:
    result = np.empty(len(prefs), dtype=int)
    for student, room in enumerate(assignment):
        result[student] = np.where(prefs[student] == room)[0][0] + 1
    return result


# written by Claude, modified by ELeanor Conner
if __name__ == "__main__":
    n_markets = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
    task = int(os.environ.get("SLURM_ARRAY_TASK_ID", "0"))
    alpha = ALPHAS[task]
    rng = np.random.default_rng(SEED + task)
    t0 = time.perf_counter()

    rows = []
    for market in range(n_markets):
        prefs = make_prefs(N_STUDENTS, alpha, rng)
        rsd_ranks = ranks(prefs, rsd(prefs, rng.permutation(N_STUDENTS)))
        lottery_ranks = ranks(prefs, rng.permutation(N_STUDENTS))
        rows.append({
            "alpha": alpha,
            "market": market,
            "rsd_avg_rank": rsd_ranks.mean(),
            "lottery_avg_rank": lottery_ranks.mean(),
            "rsd_pct_top_choice": 100 * np.mean(rsd_ranks == 1),
            "lottery_pct_top_choice": 100 * np.mean(lottery_ranks == 1),
        })

    os.makedirs("results", exist_ok=True)
    path = f"results/alpha_{alpha:.1f}.csv"
    with open(path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    elapsed = time.perf_counter() - t0
    rsd_mean = np.mean([r["rsd_avg_rank"] for r in rows])
    lottery_mean = np.mean([r["lottery_avg_rank"] for r in rows])
    print(f"alpha = {alpha:.1f}, {n_markets} markets of {N_STUDENTS} students, {elapsed:.1f} s")
    print(f"Average rank, RSD:     {rsd_mean:.2f}")
    print(f"Average rank, lottery: {lottery_mean:.2f}   (theory: {(N_STUDENTS + 1) / 2})")
    print(f"Saved {path}")