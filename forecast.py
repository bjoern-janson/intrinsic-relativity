"""Study 14. Learn sufficient subsets of sensors and test new signals."""
from collections import Counter
from itertools import combinations
from fractions import Fraction
import json

ACTIONS = range(4)
SIGNALS = range(16)


def practice(codes):
    """Only private payoffs. Each signal gets all four actions in both modes."""
    return [(x, mode, action, 3 * int(mode and action == target) - 1)
            for target, x in enumerate(codes)
            for mode in (0, 1) for action in ACTIONS]


def fit(rows):
    """Return all minimum-width projections sufficient for the payoff table."""
    fits = {}
    for mask in SIGNALS:
        table = {}
        for x, mode, action, reward in rows:
            key = x & mask, mode, action
            if table.setdefault(key, reward) != reward:
                break
        else:
            fits[mask] = table
    width = min(mask.bit_count() for mask in fits)
    return {m: t for m, t in fits.items() if m.bit_count() == width}


def decide(mask, table, x, weight, penalty=0):
    """Current forecast weight in thirds. Unknown keys and ties abstain."""
    best, choice = 0, None
    for action in ACTIONS:
        old = table.get((x & mask, 1, action))
        current = table.get((x & mask, 0, action))
        if old is None or current is None:
            continue
        score = (3 - weight) * old + weight * (current - penalty)
        if score > best:
            best, choice = score, action
    return choice


def trials():
    for codes in combinations(SIGNALS, 4):
        fits = fit(practice(codes))
        for target, x in enumerate(codes):
            for bit in range(4):
                probe = x ^ (1 << bit)
                if probe not in codes:
                    yield codes, fits, probe, target


def report():
    counts = Counter()
    by_width = {2: Counter(), 3: Counter()}
    expected = Fraction()
    unique = Counter()
    for codes, fits, probe, target in trials():
        width = next(iter(fits)).bit_count()
        choices = set()
        for mask, table in fits.items():
            forecasts = [table.get((probe & mask, 0, a)) for a in ACTIONS]
            choice = decide(mask, table, probe, 1)
            choices.add(choice)
            expected += Fraction(choice == target, len(fits))
            for c in (counts, by_width[width]):
                c["fit_probe_pairs"] += 1
                c["exact_loss_vector"] += forecasts == [-1] * 4
                c["paid"] += choice is not None
                c["helped"] += choice == target
            counts["paid_with_forecast_only"] += decide(mask, table, probe, 3) is not None
            counts["paid_at_two_thirds"] += decide(mask, table, probe, 2) is not None
            counts["paid_with_extra_cost_3"] += decide(mask, table, probe, 1, 3) is not None
            counts["paid_without_exact_loss"] += choice is not None and forecasts != [-1]*4
            counts["helped_after_three_other_targets"] += choice is not None and choice != target
        if sum((probe ^ y).bit_count() == 1 for y in codes) == 1:
            if len(choices) > 1:
                unique["disagree"] += 1
            elif target in choices:
                unique["right"] += 1
            elif None in choices:
                unique["skip"] += 1
            else:
                unique["wrong"] += 1
        counts["probes"] += 1
        counts["disagreement"] += len(choices) > 1
        counts["unanimous_help"] += choices == {target}
        counts["unanimous_wrong_send"] += len(choices) == 1 and not choices & {target, None}
        counts["unanimous_abstain"] += choices == {None}
    # Same visible probe can arise from several equally weighted sources.
    possible = Counter()
    for codes in combinations(SIGNALS, 4):
        for x in set(SIGNALS) - set(codes):
            possible[sum((x ^ code).bit_count() == 1 for code in codes)] += 1
    return dict(unique_source=dict(unique), uniform_fit_expected_hits=str(expected), source_multiplicity=dict(sorted(possible.items())), total=dict(counts), by_width={k: dict(v) for k, v in by_width.items()})


if __name__ == "__main__":
    print(json.dumps(report(), indent=2))
