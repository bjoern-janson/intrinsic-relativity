"""10. Time to correct a predicted gesture using binary replies."""
from functools import lru_cache
from itertools import combinations
import json

# Two fingers, each pressed or released. A mask is a yes/no question.
ALL = frozenset(range(4))
EXACT = tuple(frozenset([x]) for x in range(4))
FINGERS = EXACT + (frozenset([1, 3]), frozenset([2, 3]))
WEIGHTS = (990, 5, 3, 2)
# One-way delays from row to column in synchronized model ticks.
DELAY = ((0, 2, 5), (4, 0, 5), (3, 4, 0))


def subsets(states):
    for size in range(len(states)+1):
        for xs in combinations(sorted(states), size):
            yield frozenset(xs)


def roundtrips(delays):
    return tuple(tuple(d + delays[j][i] for j, d in enumerate(row))
                 for i, row in enumerate(delays))


@lru_cache(None)
def plan(states, menu, rounds):
    """Optimal success mass and executable tree. A leaf commits the display."""
    choice = max(sorted(states), key=WEIGHTS.__getitem__)
    best = WEIGHTS[choice], choice
    if rounds:
        for i, question in enumerate(menu):
            yes, no = states & question, states - question
            if not yes or not no:
                continue
            y, left = plan(yes, menu, rounds-1)
            n, right = plan(no, menu, rounds-1)
            if y+n > best[0]:
                best = y+n, (i, left, right)
    return best


def execute(tree, reply):
    """Only reply sees the hidden gesture."""
    while isinstance(tree, tuple):
        i, yes, no = tree
        tree = yes if reply(i) else no
    return tree


def timed(tree, menu, gesture, outward, inward):
    """Serial execution. A remote answer can depend on the held gesture
    only after the request arrives. The local side sees it on return.
    """
    now = 0
    replies = []

    def reply(i):
        nonlocal now
        arrived = now + outward
        bit = gesture in menu[i]
        now = arrived + inward
        replies.append((now, i, bit))
        return bit

    display = execute(tree, reply)
    return display, replies


def safe(states, menu, rounds):
    if not states:
        return True
    _, tree = plan(states, menu, rounds)
    return all(execute(tree, lambda i: x in menu[i]) == x for x in states)


def obstructions(menu, rounds):
    return [sorted(s) for s in subsets(ALL) if not safe(s, menu, rounds)
            and all(safe(s-{x}, menu, rounds) for x in s)]


def batch(menu):
    """Shortest list decided before any replies. One launch per tick."""
    for size in range(len(menu)+1):
        for indices in combinations(range(len(menu)), size):
            signatures = {tuple(x in menu[i] for i in indices) for x in ALL}
            if len(signatures) == len(ALL):
                return indices
    raise ValueError("unidentifiable gestures")


def profile(menu, delay):
    rounds = next(k for k in range(4) if safe(ALL, menu, k))
    fixed = batch(menu)
    rows = []
    for k in range(rounds+1):
        mass, tree = plan(ALL, menu, k)
        rows.append(dict(tick=k*delay, correct_per_1000=mass, tree=tree,
                         minimal_failures=obstructions(menu, k)))
    return dict(questions=[sorted(s) for s in menu], serial=rows,
                batch_indices=fixed, batch_deadline=delay+len(fixed)-1)


def report():
    r = roundtrips(DELAY)
    return dict(weights=WEIGHTS, one_way=DELAY, round_trip=r,
                reversed_round_trip=roundtrips(tuple(zip(*DELAY))),
                near=profile(EXACT, r[0][1]), far=profile(FINGERS, r[0][2]),
                near_with_fingers=profile(FINGERS, r[0][1]))


if __name__ == "__main__":
    print(json.dumps(report(), indent=2))
