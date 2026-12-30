"""05. Recover the first reciprocal pair without observing the first tick."""
import json
from functools import lru_cache
from boundary import components, nested_rules, responses

# A probe is (delay, coordinate). An answer is the full state after that delay.
# After at most seven edges a path cycles, with nontrivial cycles of length <= 6.
DELAYS = range(2, 67)
FIXED = ((2, 0), (2, 1), (2, 2), (3, 0), (3, 1))


def dataset():
    rules = list(nested_rules())
    labels = [components(responses(f, 7))[0] for f in rules]
    data = {}
    for i in range(3):
        states = [7 ^ (1 << i)] * len(rules)
        for h in range(1, DELAYS.stop):
            states = [f[x] for f, x in zip(rules, states)]
            if h in DELAYS:
                data[h, i] = bytes(states)
    return rules, labels, dict(sorted(data.items()))


def probe_name(probe):
    h, i = probe
    return f"{'ABC'[i]}@{h}"


def identify(labels, data, probes):
    answer = {}
    for p, values in zip(labels, zip(*(data[q] for q in probes))):
        if answer.setdefault(values, p) != p:
            return None
    return answer


def fixed_lower_bound(labels, data):
    """Return a short list of pairs that refute every fixed four-probe plan.

    Rule indices are just certificate hints. Check each conflict against actual
    states. The proof uses no assumption that these are the only conflicts.
    """
    conflicts = [(356, 352), (368, 352), (368, 356), (23, 6), (25, 1),
                 (44, 42), (411, 13), (415, 15), (427, 47), (64, 20),
                 (90, 45), (224, 16), (432, 420), (446, 407), (482, 384)]
    constraints = []
    for a, b in conflicts:
        if labels[a] == labels[b]:
            raise ValueError("certificate needs different targets")
        constraints.append({q for q, v in data.items() if v[a] != v[b]})

    def possible(todo, budget):
        if not todo:
            return True
        if not budget:
            return False
        return any(possible([s for s in todo if q not in s], budget-1)
                   for q in min(todo, key=len))

    if possible(constraints, 4):
        raise ValueError("certificate did not exclude four probes")
    return [list(pair) for pair in conflicts]


def groups(values):
    masks = {}
    for i, v in enumerate(values):
        masks[v] = masks.get(v, 0) | (1 << i)
    return masks


def decision_tree(labels, data, budget, last=66):
    """Search all informative first probes and all reachable answer branches."""
    targets = groups(labels)
    choices = [(q, groups(v)) for q, v in data.items() if q[0] <= last]

    @lru_cache(None)
    def solve(active, left):
        for label, mask in targets.items():
            if active & mask == active:
                return {3: "AB", 5: "AC", 6: "BC"}[label]
        if not left:
            return None
        for q, partitions in choices:
            options = {}
            for value, mask in sorted(partitions.items()):
                branch = active & mask
                if not branch:
                    continue
                if branch == active:
                    break
                child = solve(branch, left-1)
                if child is None:
                    break
                options[format(value, '03b')] = child
            else:
                return {"probe": probe_name(q), "answers": options}
        return None

    return solve((1 << len(labels))-1, budget)


def invariant_counts(rules):
    """Track all three perturbed states together until a repeated triple."""
    totals = [0, 0]
    for f in rules:
        pair = components(responses(f, 7))[0]
        states = (6, 5, 3)
        seen = set()
        common = {pair, 7}
        while states not in seen:
            seen.add(states)
            states = tuple(f[x] for x in states)
            common.intersection_update(components(tuple(7 ^ x for x in states)))
        totals[0] += pair in common
        totals[1] += 7 in common
    return totals


def report():
    rules, labels, data = dataset()
    fixed = identify(labels, data, FIXED)
    tree = decision_tree(labels, data, 3, 4)
    if not fixed or not tree or decision_tree(labels, data, 2) is not None:
        raise ValueError("unexpected recovery result")
    if decision_tree(labels, data, 3, 3) is not None:
        raise ValueError("earlier three-probe strategy exists")
    return dict(rules=len(rules), delay_representatives=len(DELAYS),
                always_present_pair_and_triple_counts=invariant_counts(rules),
                fixed_plan=list(map(probe_name, FIXED)),
                fixed_distinct_records=len(fixed),
                fixed_lower_bound_rule_pairs=fixed_lower_bound(labels, data),
                adaptive_plan=tree)


if __name__ == "__main__":
    print(json.dumps(report(), indent=2))
