import numpy as np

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