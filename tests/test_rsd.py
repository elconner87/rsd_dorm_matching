import os
import sys
import numpy as np

# used help from Claude but written by Eleanor Conner
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from rsd import make_prefs, ranks, rsd


def test_rsd_small():
    # Worked out by hand to find student 1 picks first and takes room 0,
    # student 0 takes room 1 (room 0 is gone), student 2 gets room 2.
    prefs = np.array([[0, 1, 2], [0, 2, 1], [0, 1, 2]])
    assert rsd(prefs, [1, 0, 2]) == [1, 0, 2]


def test_rsd_gives_every_room_to_exactly_one_student():
    rng = np.random.default_rng(1)
    prefs = make_prefs(50, 0.5, rng)
    assignment = rsd(prefs, rng.permutation(50))
    assert sorted(assignment) == list(range(50))


def test_first_picker_always_gets_top_choice():
    rng = np.random.default_rng(2)
    prefs = make_prefs(50, 0.3, rng)
    order = rng.permutation(50)
    assignment = rsd(prefs, order)
    first = order[0]
    assert assignment[first] == prefs[first][0]


def test_alpha_one_gives_everyone_the_same_ranking():
    rng = np.random.default_rng(3)
    prefs = make_prefs(20, 1.0, rng)
    assert all((row == prefs[0]).all() for row in prefs)


def test_ranks_counts_top_choice_as_one():
    prefs = np.array([[2, 0, 1], [1, 2, 0]])
    assert list(ranks(prefs, [2, 0])) == [1, 3]


def test_rsd_matches_theory_when_tastes_are_independent():
    # with alpha = 0, the i-th picker chooses the best of the rooms left,
    # which gives an average rank of (n+1)/n * (1/2 + 1/3 + ... + 1/(n+1)).
    n = 200
    theory = (n + 1) / n * sum(1 / k for k in range(2, n + 2))
    rng = np.random.default_rng(4)
    averages = []
    for _ in range(100):
        prefs = make_prefs(n, 0.0, rng)
        averages.append(ranks(prefs, rsd(prefs, rng.permutation(n))).mean())
    assert abs(np.mean(averages) - theory) < 0.2
