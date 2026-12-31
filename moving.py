"""Study 23. Run python3 moving.py to print the reproducible census."""
from collections import Counter
from itertools import product
import json

POLICIES = ("live", "frozen", "explore", "invert", "decoded", "blind")


def majority(register):
    return int(2 * sum(register) > len(register))


def run(history, world, policy="live"):
    """Return probes through the first repeated controller state and known bits."""
    if not len(history) % 2 or len(world) != 3 or policy not in POLICIES:
        raise ValueError("Expected odd history, three-bit world and known policy")
    if any(x not in (0, 1) for x in (*history, *world)):
        raise ValueError("Expected binary values")
    key, *answers = world
    dial = 0 if policy == "blind" else key
    known = [key, None, None]
    register = (*history[1:], key)
    seen, probes = set(), []
    while dial == key:
        state = (register, tuple(known) if policy == "explore" else ())
        if state in seen:
            break
        seen.add(state)
        j = majority(history if policy == "frozen" else register)
        if policy == "explore" and known[j + 1] is not None and known[2 - j] is None:
            j = 1 - j
        flip = int(policy in ("invert", "decoded"))
        display = answers[j] ^ flip
        known[j + 1] = display ^ flip
        signal = display if policy == "invert" else known[j + 1]
        probes.append(j)
        register = (*register[1:], signal)
    return tuple(probes), tuple(known)


def cases(n):
    for bits in product((0, 1), repeat=n + 3):
        yield bits[:n], bits[n:]


def report():
    counts = {p: Counter() for p in POLICIES}
    pairs = Counter()
    for h, w in cases(3):
        outcomes = {}
        for p in POLICIES:
            _, known = run(h, w, p)
            outcomes[p] = 2 ** known.count(None)
            counts[p][str(outcomes[p])] += 1
        pairs[f"{outcomes['live']} to {outcomes['invert']}"] += 1
    lengths = {}
    for n in range(1, 10, 2):
        full = sum(None not in run(h, w)[1] for h, w in cases(n))
        lengths[str(n)] = dict(total=2 ** (n + 3), complete=full)
    return dict(remaining_tables=counts, live_to_invert=pairs, odd_lengths=lengths)


if __name__ == "__main__":
    print(json.dumps(report(), indent=2, sort_keys=True))
