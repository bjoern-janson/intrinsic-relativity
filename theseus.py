"""08. Seven physical schedules for the same two-role swap machine."""
from itertools import product
from collections import Counter
import json

BITS = tuple(product(range(2), repeat=2))
OLD, NEW = "ab", "xy"
# Each pair lists the material occupants of roles A and B. Repeated letters
# denote a shared site. The capital pair is an inactive archive.
SCHEDULE = {
    "A": ("ab",) * 7,
    "B": ("ab", "ab", "xb", "xy", "xy", "xy", "xy"),
    "C": ("ab", "ab", "ab", "xy", "xy", "xy", "xy"),
    "D": ("ab", "ab", "UV", "xy", "xy", "xy", "xy"),
    "E": ("ab",) * 3 + ("ab xy",) * 4,
    "F": ("ab",) * 2 + ("xy",) * 5,
    "G": ("ab", "ab", "ay az", "ay az", "xy wz", "xy wz", "xy wz"),
}
AND = (0, 0, 0, 1)
OR = (0, 1, 1, 1)


def lane(world, t, branch):
    pairs = SCHEDULE[world][t].split()
    return pairs[branch % len(pairs)]


def read(state, pair):
    return tuple(state[i] for i in pair)


def swap(pair, pulse=0):
    a, b = pair
    return b ^ pulse, a


def advance(world, t, state, tape, pulse, merge):
    """Update into tick t. Pulse is a shared environmental input."""
    if world == "F" and t >= 2:
        return dict(zip(NEW, tape[t]))
    if world == "D" and t in (2, 3):
        return dict(zip(lane(world, t, 0), read(state, lane(world, t-1, 0))))
    if world == "G" and t == 3:
        return {"a": merge[2*state["y"] + state["z"]] ^ pulse,
                "y": state["a"], "z": state["a"]}
    out = {}
    for branch, dest in enumerate(SCHEDULE[world][t].split()):
        source = lane(world, t-1, branch)
        out.update(zip(dest, swap(read(state, source), pulse)))
    return out


def run(world, initial, inputs, merge=AND, flip=None):
    """An optional (time, material sites) flip occurs after the scheduled write."""
    tape = [initial]
    for pulse in inputs:
        tape.append(swap(tape[-1], pulse))
    history = [dict(zip(OLD, initial))]
    for t, pulse in enumerate(inputs, 1):
        state = advance(world, t, history[-1], tape, pulse, merge)
        if flip and t == flip[0]:
            for site in flip[1]:
                state[site] ^= 1
        history.append(state)
    return history


def observe(history, world, branch, t):
    return read(history[t], lane(world, t, branch))


def assay(world, branch, merge):
    path = [lane(world, t, branch) for t in range(7)]
    hits = Counter()
    for before, after in BITS:
        inputs = (before, 0, 0, 0, after, 0)
        final = set()
        for initial in BITS:
            base = run(world, initial, inputs, merge)
            final.add(observe(base, world, branch, 6))
            control = run("A", initial, inputs)
            if all(observe(base, world, branch, t) == observe(control, "A", 0, t)
                   for t in range(7) if path[t] != "UV"):
                hits["matches"] += 1
            reciprocal = joint = True
            for t in range(1, 6):
                for i, site in enumerate(path[t]):
                    changed = run(world, initial, inputs, merge, (t, site))

                    def differs(at, role):
                        key = path[at][role]
                        return changed[at][key] != base[at][key]

                    if t == 1:
                        hits["early"] += (observe(changed, world, branch, 6)
                                          != observe(base, world, branch, 6))
                    if t == 5:
                        hits["late"] += differs(6, 1-i)
                    if not differs(t+1, 1-i):
                        reciprocal = False
                    sites = {pair[i] for pair in SCHEDULE[world][t].split()}
                    together = run(world, initial, inputs, merge, (t, sites))
                    dest = path[t+1][1-i]
                    if together[t+1][dest] == base[t+1][dest]:
                        joint = False
            hits["feedback"] += reciprocal
            hits["joint"] += joint
        hits["min_states"] = min(hits.get("min_states", 4), len(final))
    return dict(original_sites=len(set(OLD) & set(path[-1])),
                overlap_all=all(set(a) & set(b) for a, b in zip(path, path[1:])),
                matches=hits["matches"], min_states=hits["min_states"],
                early=hits["early"], feedback=hits["feedback"], joint=hits["joint"], late=hits["late"])


def mergers():
    for table in product(range(2), repeat=4):
        if table[0] == 0 and table[3] == 1:
            yield table


def input_sweep(world, branch, merge):
    matches = 0
    for initial, inputs in product(BITS, product(range(2), repeat=6)):
        base = run(world, initial, inputs, merge)
        control = run("A", initial, inputs)
        matches += observe(base, world, branch, 6) == observe(control, "A", 0, 6)
    return matches


def report():
    rows = {}
    for w in SCHEDULE:
        for b in range(len(SCHEDULE[w][-1].split())):
            for m in ((AND, OR) if w == "G" else (AND,)):
                name = w + "/" + lane(w, 6, b)
                if w == "G":
                    name += "/AND" if m == AND else "/OR"
                rows[name] = assay(w, b, m)
                rows[name]["final_matches_of_256"] = input_sweep(w, b, m)
    return {"runs_per_row": 16, "flips_per_window": 32,
            "agreement_preserving": list(mergers()),
            "symmetric_among_these": [m for m in mergers() if m[1] == m[2]],
            "worlds": rows}


if __name__ == "__main__":
    print(json.dumps(report(), indent=2))
