"""09. How many messages survive a reliable zero-versus-positive tick test?"""
from itertools import combinations, product
import json


def orbit(rule, start, horizon):
    """Positive-time records. None means every positive time."""
    seen = set()
    x = start
    while horizon is None or len(seen) < horizon:
        x = rule[x]
        if x in seen:
            break
        seen.add(x)
    return seen


def reader(rule, code, horizon):
    """A state must determine both the starting record and whether it ran."""
    decode = {x: (x, False) for x in code}
    for x in code:
        for record in orbit(rule, x, horizon):
            target = (x, True)
            if decode.setdefault(record, target) != target:
                return None
    return decode


def capacity(rule, horizon):
    states = range(len(rule))
    for size in range(len(rule) // 2, 0, -1):
        for code in combinations(states, size):
            if reader(rule, code, horizon) is not None:
                return size
    return 0


def census():
    histograms = {}
    for h in (1, 2, 3, 4, None):
        bins = {"reversible": [0]*3, "irreversible": [0]*3}
        for rule in product(range(4), repeat=4):
            kind = "reversible" if len(set(rule)) == 4 else "irreversible"
            bins[kind][capacity(rule, h)] += 1
        histograms[str(h) if h else "unbounded"] = bins
    return histograms


# Study 08 swap with a constant pulse. State number is 2*A+B.
def tick(x, pulse):
    a, b = divmod(x, 2)
    return 2 * (b ^ pulse) + a


def replacement_trace(start, pulses, replacements):
    """A fresh site receives the full update on selected ticks."""
    trace = [(0, start)]
    for t, (u, replace) in enumerate(zip(pulses, replacements, strict=True), 1):
        site, x = trace[-1]
        trace.append((t if replace else site, tick(x, u)))
    return trace


def history(start, pulses, mode):
    """Physical trace for the auditor. Only the last value reaches the reader."""
    if mode == "pause":
        return [(0, start)] + [(None, start)] * len(pulses) + [(len(pulses)+1, start)]
    if mode not in ("live", "fresh"):
        raise ValueError(mode)
    return replacement_trace(start, pulses, [mode == "fresh"] * len(pulses))


def replacement_census(n):
    schedules = list(product((0, 1), repeat=n))
    largest = 0
    cases = 0
    for start, pulses in product(range(4), schedules):
        records = set()
        for flags in schedules:
            trace = replacement_trace(start, pulses, flags)
            records.add(tuple(value for site, value in trace))
            cases += 1
        largest = max(largest, len(records))
    return dict(ticks=n, schedules=len(schedules), histories=cases,
                max_distinct_value_traces_per_start_and_input=largest)


def reservoir(h):
    """A reversible joint rule. Index = visible record * h + hidden phase."""
    if h < 1:
        raise ValueError("the horizon must be positive")
    rule = list(range(4*h))
    for message in (0, 1):
        cycle = [message*h] + [(message+2)*h + j for j in range(h)]
        for x, y in zip(cycle, cycle[1:] + cycle[:1]):
            rule[x] = y
    return tuple(rule)


def report():
    cycle = tuple(tick(x, 1) for x in range(4))
    marker = (2, 3, 2, 3)
    return {
        "replacement": replacement_census(6),
        "capacity_histograms_by_horizon": census(),
        "bin_index": "maximum number of messages recoverable with the run flag",
        "examples": {
            "pulsed_swap": cycle,
            "marker": marker,
            "pulsed_swap_trace_from_zero": [x for _, x in history(0, [1]*4, "live")],
            "marker_reader": reader(marker, (0, 1), None),
        },
    }


if __name__ == "__main__":
    print(json.dumps(report(), indent=2))
