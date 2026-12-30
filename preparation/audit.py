"""Exploratory extension. Keep the published 0-15 results and trainer intact."""
from collections import Counter
import json
from . import run


def split(rows, seed):
    """Shuffle predicted examples without looking at actual destinations."""
    order = run.np.random.default_rng(3000 + seed).permutation(len(rows))
    return [[rows[i] for i in order[j::2]] for j in (0, 1)]


def score(halves, policies, held, edges):
    """Score only after fitting. A valid word cannot collide at either endpoint."""
    scores = Counter(paired=0, included=0, excluded=0, labelled_correct=0,
                     both=0, neither=0, eligible=len(held), valid_words=0,
                     copied_label=0, excluded_conflict=0)
    for j, rows in enumerate(halves):
        # Use ground truth only here, to avoid calling a false label a proof.
        other = [(s, g, i) for s, g, i in halves[1-j]
                 if run.walk(edges, s, run.WORDS[i]) == g]
        for s, g, label in rows:
            if (s, g) not in held:
                continue
            valid = {i for i, w in enumerate(run.WORDS) if run.walk(edges, s, w) == g}
            inside, outside = policies[j](s, g), policies[1-j](s, g)
            a, b = inside in valid, outside in valid
            conflict = any(i == outside and ((s == x) != (g == y)) for x, y, i in other)
            if conflict and b:
                raise ValueError("permutation contradiction")
            scores.update(paired=1, included=int(a), excluded=int(b),
                          labelled_correct=int(label in valid), both=int(a and b),
                          neither=int(not (a or b)), valid_words=len(valid),
                          copied_label=int(inside == label), excluded_conflict=int(conflict))
    return scores


def rehearsal(seed, count):
    """Compare two half-sized students on exactly the same synthetic targets."""
    edges, order = run.world(seed)
    steps, _ = run.dataset(edges, order, count)
    model = run.fit(steps, 2, run.N, seed + 1000)
    halves = split(list(run.imagined(model)), seed)
    policies = [run.fit(rows, run.N, 8, seed + 2000) for rows in halves]
    # Only the evaluator sees the full task set and real outcomes.
    _, demos = run.dataset(edges, order, 3)
    exposed = {(s, g) for s, g, _ in demos}
    tasks = {(s, run.walk(edges, s, w)) for s in range(run.N) for w in run.WORDS}
    return score(halves, policies, tasks - exposed, edges)


def report():
    result = {}
    for count in (1, 3):
        totals, paired = Counter(), Counter()
        rows = []
        for seed in range(16, 80):
            trial = run.trial(seed, count)
            test = rehearsal(seed, count)
            if trial["held_out"] != test["eligible"]:
                raise ValueError("inconsistent evaluation sets")
            totals.update(trial)
            paired.update(test)
            rows.append(dict(seed=seed, n=trial["held_out"], planner=trial["held_out_planner"],
                             student=trial["held_out_student"], table=trial["held_out_table"],
                             paired=test["paired"], included=test["included"], excluded=test["excluded"]))
        result[str(count)] = dict(replication=dict(sorted(totals.items())),
                                  rehearsal=dict(sorted(paired.items())), worlds=rows)
    return result


if __name__ == "__main__":
    print(json.dumps(report(), indent=2))
