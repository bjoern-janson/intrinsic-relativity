"""Study 13. Exact finite histories of private returns from transfers."""
from collections import Counter
from itertools import product
import json

ROUTES = range(3)
LENGTH = 6
BONUS = 3
COST = 1


def settle(action, request, live):
    """The donor can abstain (None) or send one of two resources."""
    success = action is not None and action == request
    return (BONUS * live * success - COST * (action is not None), 2 * success)


class Learner:
    """Estimate gross return by route and either outgoing action or match."""
    def __init__(self, feature):
        self.feature = feature
        self.data = Counter()
        self.count = Counter()

    def key(self, route, action, request):
        return route, (action == request if self.feature == 'match' else action)

    def observe(self, route, action, request, payoff):
        k = self.key(route, action, request)
        self.data[k] += payoff + COST
        self.count[k] += 1

    def send(self, route, request, *, gate=1):
        # gate is a supplied multiplier on gross return, including zero.
        for action in (0, 1):
            k = self.key(route, action, request)
            if gate * self.data[k] > COST * self.count[k]:
                return action
        return None


def train(history, feature, replay=False):
    learner = Learner(feature)
    for route, bits in enumerate(history):
        for live in bits:
            for action in (0, 1):
                payoff = (3 * live * (action == 0) - 1 if replay
                          else settle(action, 0, live)[0])
                learner.observe(route, action, 0, payoff)
    return learner


def pair(left, right, request=1):
    """Simultaneous choices at the cut. Only incoming transfers now benefit us."""
    x = left.send(0, request)
    y = right.send(0, request)
    cost_x, gain_y = settle(x, request, False)
    cost_y, gain_x = settle(y, request, False)
    if x is not None:
        left.observe(0, x, request, cost_x)
    if y is not None:
        right.observe(0, y, request, cost_y)
    return (x, y), (cost_x + gain_x, cost_y + gain_y)


def histories():
    # Each route has a different reliability, including one impossible return.
    # Group by return count since order never enters either learner's policy.
    from math import comb
    for counts in product(range(LENGTH + 1), repeat=3):
        mass = 1
        rows = []
        for n, p in zip(counts, (3, 1, 0)):
            mass *= comb(LENGTH, n) * p**n * (4-p)**(LENGTH-n)
            rows.append((1,) * n + (0,) * (LENGTH-n))
        if mass:
            yield tuple(rows), mass


def report():
    totals = Counter()
    duration = Counter()
    for history, w in histories():
        totals["mass"] += w
        a = train(history, "match")
        b = train(history, "action")
        replay = train(history, "match", replay=True)
        picked = tuple(r for r in ROUTES if a.send(r, 0) is not None)
        totals["exact_selection"] += w * (picked == (0,))
        for r in ROUTES:
            totals[f"send_route_{r}"] += w * (r in picked)
        for learner, label in ((a, "match"), (b, "action")):
            act = learner.send(0, 1)
            totals[label + "_paid"] += w * (act is not None)
            totals[label + "_helped"] += w * (settle(act, 1, False)[1] > 0)
            totals[label + "_informed_paid"] += w * (learner.send(0, 1, gate=0) is not None)
        totals["replay_disagreement"] += w * any(
            a.send(r, q) != replay.send(r, q) for r in ROUTES for q in (0, 1))
        steps = 0
        while (act := a.send(0, 1)) is not None:
            a.observe(0, act, 1, settle(act, 1, False)[0])
            steps += 1
        duration[steps] += w
    mass = totals.pop("mass")
    both = Counter()
    # Independent histories on the high-return route, including every ordering.
    sequences = list(product((0, 1), repeat=LENGTH))
    for x, y in product(sequences, repeat=2):
        left, right = train((x,), "match"), train((y,), "match")
        actions, balances = pair(left, right)
        both[actions.count(1)] += 3**(sum(x) + sum(y))
    return dict(denominator=mass, numerators=dict(totals),
                pair_denominator=4**(2*LENGTH), donors_in_pair=dict(sorted(both.items())),
                paid_trials_after_silent_cut=dict(sorted(duration.items())))


if __name__ == "__main__":
    print(json.dumps(report(), indent=2))
