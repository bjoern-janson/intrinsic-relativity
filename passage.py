"""Two matched histories, one readout and two possible later encounters."""
from collections import Counter, deque
from itertools import product
import json

STATES = range(4)
MAPS = tuple(product(STATES, repeat=4))


def step(pair, rule):
    return tuple(sorted(rule[x] for x in pair))


def visible(pair):
    return pair[0] // 2 != pair[1] // 2


def classify(rules):
    """Shortest revealing word and shortest word leaving no future test."""
    start = (0, 1)
    queue = deque([(start, "")])
    paths = {}
    while queue:
        pair, word = queue.popleft()
        if pair in paths:
            continue
        paths[pair] = word
        for symbol, rule in zip("AB", rules):
            queue.append((step(pair, rule), word + symbol))
    live = {p for p in paths if visible(p)}
    while True:
        expanded = live | {p for p in paths if any(step(p, r) in live for r in rules)}
        if expanded == live:
            break
        live = expanded
    reveal = next((w for p, w in paths.items() if visible(p)), None)
    erase = next((w for p, w in paths.items() if p not in live), None)
    return reveal, erase


def census():
    counts = Counter()
    shortest = Counter()
    for a, b in product(MAPS, repeat=2):
        reveal, erase = classify((a, b))
        if reveal is None:
            counts["inaccessible"] += 1
            continue
        shortest[len(reveal)] += 1
        counts["persistent" if erase is None else "erasable"] += 1
        ab = visible(step(step((0, 1), a), b))
        ba = visible(step(step((0, 1), b), a))
        counts["different_final_visibility_by_order"] += ab != ba
    return dict(rules=len(MAPS)**2, counts=dict(counts),
                shortest_reveal=dict(sorted(shortest.items())))


if __name__ == "__main__":
    print(json.dumps(census(), indent=2))
