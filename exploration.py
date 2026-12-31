"""Finite search schedules for Study 17. See EXPLORATION_PLAN.md."""
from collections import Counter
from itertools import product
import json

LANES = range(3)
WORLDS = tuple(product(LANES, LANES, range(7, 22), (2, 3, 4, 5, 6, None)))


def policy(world, mode, rounds=0, fee=0):
    target, hint, _, marker = world
    if mode == "separate":
        return tuple(worker for _ in range(8) for worker in LANES)
    if mode == "controller":
        remaining = [8, 8, 8]
        order = []
        while any(remaining):
            lane = remaining.index(max(remaining))
            remaining[lane] -= 1
            order.append(lane)
        return tuple(order)
    if mode == "monitor":
        # Follow-up only. Check after each round, stop at marker or deadline.
        if fee not in (0, 1) or rounds not in range(1, 7):
            raise ValueError("outside follow-up")
        history = ()
        leader = hint
        for r in range(1, rounds+1):
            history += tuple(LANES)
            if marker == r:
                leader = target
                break
        return history + (leader,) * (24 - len(history) - fee*r)
    if not (1 <= rounds <= 6 and fee in (0, 1, 3)):
        raise ValueError("outside design")
    prefix = tuple(LANES) * rounds
    # The only observations at pooling are the visible markers and first hint.
    visible = target if marker is not None and marker <= rounds else None
    leader = hint if visible is None else visible
    left = 24 - len(prefix) - fee
    if mode == "commit":
        tail = (leader,) * left
    elif mode == "protected":
        tail = tuple(leader if i % 2 == 0 else (i//2) % 3 for i in range(left))
    elif mode == "ignore":
        tail = tuple(i % 3 for i in range(left))
    else:
        raise ValueError(mode)
    return prefix + tail


def score(mode, rounds=0, fee=0):
    totals = Counter()
    for world in WORLDS:
        target, hint, depth, marker = world
        path = policy(world, mode, rounds, fee)
        levels = [path.count(i) for i in LANES]
        hit = levels[target] >= depth
        group = "correct" if target == hint else "wrong"
        totals[group] += hit
        if marker is None:
            totals[group + "_absent"] += hit
        totals["cells"] += len(path)
        totals["lanes4"] += sum(n >= 4 for n in levels)
        totals["depths"] += max(levels)
    return dict(totals)


def census():
    data = {m: score(m) for m in ("separate", "controller")}
    for fee, mode in product((0, 1, 3), ("commit", "protected", "ignore")):
        data[f"{mode}_fee{fee}"] = [score(mode, r, fee) for r in range(1, 7)]
    for fee in (0, 1):
        data[f"monitor_fee{fee}"] = [score("monitor", r, fee) for r in range(1, 7)]
    return dict(worlds=len(WORLDS), denominators=dict(correct=270, wrong=540,
                correct_absent=45, wrong_absent=90), totals=data)


if __name__ == "__main__":
    print(json.dumps(census(), indent=2))
