"""Finite partial identification. Run from the repository root."""
from collections import defaultdict
from itertools import combinations
import json

from delayed import FIXED, dataset, probe_name


def bounds(alternatives, universe):
    """Project complete fact sets. Keep joint alternatives for later queries."""
    universe = frozenset(universe)
    options = frozenset(map(frozenset, alternatives))
    if not options:
        raise ValueError("no compatible model")
    possible = frozenset.union(*options)
    if not possible <= universe:
        raise ValueError("fact outside the declared universe")
    return dict(necessary=frozenset.intersection(*options), possible=possible,
                excluded=universe - possible, alternatives=options)


def cells(models, record, facts, universe):
    """Group deterministic models by their transcript, then bound facts."""
    grouped = defaultdict(list)
    for model in models:
        grouped[record(model)].append(facts(model))
    return {key: (len(rows), bounds(rows, universe)) for key, rows in grouped.items()}


def common_classes(*profiles):
    """Finest answer recoverable separately from every aligned profile."""
    if not profiles or len({len(p) for p in profiles}) != 1:
        raise ValueError("supply aligned profiles on a common model class")
    parent = list(range(len(profiles[0])))

    def root(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    for profile in profiles:
        first = {}
        for i, record in enumerate(profile):
            parent[root(i)] = root(first.setdefault(record, i))
    parts = defaultdict(set)
    for i in range(len(parent)):
        parts[root(i)].add(i)
    return list(parts.values())


def members(mask):
    return ''.join(name for i, name in enumerate("ABC") if mask & (1 << i))


def decoder(labels, data, probes):
    groups = cells(range(len(labels)), lambda i: tuple(data[q][i] for q in probes),
                   lambda i: members(labels[i]), "ABC")
    result = {}
    for key, (size, bound) in sorted(groups.items()):
        row = {k: ''.join(sorted(bound[k])) for k in ("necessary", "possible", "excluded")}
        row["pairs"] = sorted(''.join(sorted(x)) for x in bound["alternatives"])
        row["rules"] = size
        result[",".join(format(x, "03b") for x in key)] = row
    return result


def profile(rows):
    exact = partial = unknown = 0
    for row in rows.values():
        if len(row["pairs"]) == 1:
            exact += row["rules"]
        elif row["necessary"]:
            partial += row["rules"]
        else:
            unknown += row["rules"]
    return dict(exact=exact, one_member_only=partial, no_member=unknown)


def partitions(values):
    masks = defaultdict(int)
    for i, value in enumerate(values):
        masks[value] |= 1 << i
    return tuple(masks.values())


def guaranteed_score(a, b, targets):
    """Count exact cases, rejecting any plan that sometimes certifies nobody."""
    score = 0
    for left in a:
        for right in b:
            cell = left & right
            if cell:
                # Specific to the three possible two-element subsets of ABC.
                n = sum(bool(cell & mask) for mask in targets)
                if n == 3:
                    return -1
                if n == 1:
                    score += cell.bit_count()
    return score


def report():
    _, labels, data = dataset()
    def summary(qs):
        return dict(probes=list(map(probe_name, qs)), **profile(decoder(labels, data, qs)))

    single = [summary([q]) for q in data]
    groups = {q: partitions(values) for q, values in data.items()}
    targets = partitions(labels)
    scores = [(guaranteed_score(groups[q], groups[p], targets), (q, p))
              for q, p in combinations(data, 2)]
    best = max(x for x, _ in scores)
    winner = min((qs for x, qs in scores if x == best), key=lambda qs: qs[::-1])
    short = ((2, 0), (3, 0))
    common = common_classes(data[2, 0], data[3, 0])
    shared = [dict(rules=len(c), pairs=sorted({members(labels[i]) for i in c}),
                   outputs=[sorted({data[q][i] for i in c}) for q in short])
              for c in sorted(common, key=len)]
    return dict(rules=len(labels), common_answers_2_3=shared,
                common_classes_2_3_4=len(common_classes(*(data[h, 0] for h in (2, 3, 4)))),
                single_probes=len(single),
                best_single_coverage=max(len(labels)-x["no_member"] for x in single),
                best_single_exact=max(x["exact"] for x in single),
                fixed_prefixes=[summary(FIXED[:i]) for i in range(len(FIXED)+1)],
                first_probe=decoder(labels, data, short[:1]),
                short=summary(short), short_decoder=decoder(labels, data, short),
                distinct_probe_pairs=len(scores), guaranteed_plans=sum(x >= 0 for x, _ in scores),
                best_guaranteed_exact=summary(winner))


if __name__ == "__main__":
    print(json.dumps(report(), indent=2))
