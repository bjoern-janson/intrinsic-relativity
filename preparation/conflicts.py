"""One-route diagnostic. Flag choices before consulting the actual edges."""
from collections import Counter
import json
from . import audit, run


def flags(rows, s, g):
    return {i for x, y, i in rows if (s == x) != (g == y)}


def trial(seed):
    edges, order = run.world(seed)
    steps, _ = run.dataset(edges, order, 1)
    model = run.fit(steps, 2, run.N, seed + 1000)
    halves = audit.split(list(run.imagined(model)), seed)
    _, demos = run.dataset(edges, order, 3)
    exposed = {(s, g) for s, g, _ in demos}
    scores = Counter()
    for j, rows in enumerate(halves):
        policy = run.fit(rows, run.N, 8, seed + 2000)
        clean = [(x,y,i) for x,y,i in rows if run.walk(edges,x,run.WORDS[i]) == y]
        for s, g, _ in halves[1-j]:
            if (s, g) in exposed:
                continue
            choice = policy(s, g)
            blocked = flags(rows, s, g)
            valid = {i for i,w in enumerate(run.WORDS) if run.walk(edges,s,w) == g}
            if not valid:
                continue
            hit = choice in valid
            scores["flag" if choice in blocked else "clear"] += 1
            scores["flag_hit" if choice in blocked else "clear_hit"] += int(hit)
            scores["verified_conflicts"] += int(choice in flags(clean, s, g))
            scores["flagged_options"] += len(blocked)
            scores["valid_options"] += len(valid)
    return scores


def report():
    result = {}
    for start in (16, 80):
        rows = [trial(i) for i in range(start, start+64)]
        result[str(start)] = dict(totals=dict(sum(rows, Counter())), worlds=rows)
    return result


if __name__ == "__main__":
    print(json.dumps(report(), indent=2))
