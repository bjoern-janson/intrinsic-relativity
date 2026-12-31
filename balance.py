"""Study 16. Exhaust every strict unilateral improvement in four-agent worlds."""
from collections import Counter
from itertools import product
import json

STATES = range(16)
BITS = (1, 2, 4, 8)


def payoff(x, i, costs, marginal, bonus, threshold):
    n = x.bit_count()
    return marginal*n + bonus*(n >= threshold) - costs[i]*bool(x & BITS[i])


def analyze(costs, marginal, bonus, threshold):
    pay = [tuple(payoff(x, i, costs, marginal, bonus, threshold)
                 for i in range(4)) for x in STATES]
    maxima = tuple(map(max, zip(*pay)))
    good = {x for x in STATES if x.bit_count() >= threshold and min(pay[x]) > 0}
    absolute = {x for x in good if pay[x] == maxima}
    moves = [{x ^ b for i, b in enumerate(BITS) if pay[x ^ b][i] > pay[x][i]}
             for x in STATES]
    sinks = {x for x in STATES if not moves[x]}
    stable = sinks & good
    # Propagate all reachable endpoints, including paths of unequal lengths.
    ends = [{x} if x in sinks else set() for x in STATES]
    for _ in range(15):
        for x in STATES:
            for y in moves[x]:
                ends[x].update(ends[y])
    assert all(ends)
    robust = {x for x in stable if all(ends[x ^ b] <= stable for b in BITS)}
    exact = {x for x in robust if all(ends[x ^ b] == {x} for b in BITS)}
    return dict(good=good, absolute=absolute, stable=stable, robust=robust,
                exact=exact, ends=ends, moves=moves)


def census():
    totals = Counter()
    no_partial = Counter()
    by_k = {k: Counter() for k in range(1, 5)}
    for costs, m, b, k in product(product((1, 2, 3), repeat=4),
                                  range(5), range(6), range(1, 5)):
        w = analyze(costs, m, b, k)
        hits = dict(worlds=True, **{key: bool(w[key]) for key in
                                   ("good", "absolute", "stable", "robust", "exact")},
                    global_balance=all(e <= w["stable"] for e in w["ends"]),
                    global_absolute=all(e <= w["absolute"] for e in w["ends"]),
                    possible_from_zero=bool(w["ends"][0] & w["stable"]),
                    guaranteed_from_zero=w["ends"][0] <= w["stable"],
                    schedule_sensitive=any(e & w["stable"] and e - w["stable"]
                                           for e in w["ends"]))
        totals.update(hits)
        if m == 0 and k > 1:
            no_partial.update(hits)
        by_k[k].update(hits)
    return dict(total=dict(totals), no_partial=dict(no_partial), by_threshold={k: dict(v) for k, v in by_k.items()})


if __name__ == "__main__":
    print(json.dumps(census(), indent=2))
