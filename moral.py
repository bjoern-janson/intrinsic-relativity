"""Study 12. Exact binary transfer experiments with reset between offers."""
from collections import Counter
from itertools import combinations, product
import json

CUES = ("ancestry", "goal", "resemblance", "communication", "dependence",
        "history", "reciprocity", "audience")
HISTORY = 1 << CUES.index("history")
MASKS = range(1 << len(CUES))
SINGLES = tuple(1 << i for i in range(len(CUES)))
MODELS = (*MASKS, "welfare", "gesture", "boundary")
EXTERNAL = tuple(product(MASKS, (False, True)))
EMPTY = (0, True)
SHAM = (0, False)
FIXED = (EMPTY, *((bit, True) for bit in SINGLES), SHAM)


def transfer(model, cues, effective, *, clamp=None):
    """Clamp only the internal membership register. Other inputs stay fixed."""
    if model == "gesture":
        return True
    if model == "welfare":
        return effective
    if model == "boundary":
        member = bool(cues & HISTORY) if clamp is None else clamp
        return effective and member
    return effective and bool(model & cues)


def trace(model, offers):
    return tuple(transfer(model, *offer) for offer in offers)


def compatible(observations):
    return [m for m in MODELS if all(transfer(m, *q) == y for q, y in observations)]


def adaptive(ask):
    """Identify a behavioral class. Return its direct rule as representative."""
    if ask(*EMPTY):
        return "gesture" if ask(*SHAM) else "welfare"
    return sum(bit for bit in SINGLES if ask(bit, True))


def report():
    profiles = Counter(trace(m, EXTERNAL) for m in MODELS)
    probes = {"partner": (255, True), "history_only": (HISTORY, True),
              "stranger": EMPTY, "ineffective": SHAM,
              "all_except_history": (255 ^ HISTORY, True)}
    observations = []
    remaining = {}
    for name, offer in probes.items():
        observations.append((offer, transfer("boundary", *offer)))
        remaining[name] = len(compatible(observations))

    # Each pair must differ somewhere in any successful fixed design.
    pairs = [(255, 255 ^ bit) for bit in SINGLES]
    pairs.extend([(255, "welfare"), ("welfare", "gesture")])
    required = [[q for q in EXTERNAL if transfer(a, *q) != transfer(b, *q)]
                for a, b in pairs]
    conjunctions = [a | b for a, b in combinations(SINGLES, 2)]
    depths = Counter()
    for model in (*MASKS, "welfare", "gesture"):
        calls = []

        def ask(x, ok):
            calls.append((x, ok))
            return transfer(model, x, ok)

        adaptive(ask)
        depths[len(calls)] += 1
    return dict(cues=CUES, models=len(MODELS), offers=len(EXTERNAL),
                external_classes=len(profiles),
                class_sizes=dict(Counter(profiles.values())),
                matches_after_each_observation=remaining,
                survivors=compatible(observations),
                fixed_plan=FIXED, forced_difference_set_sizes=list(map(len, required)),
                adaptive_depths_by_class=dict(depths),
                clamp_off_at_history={str(m): transfer(m, HISTORY, True, clamp=False)
                                      for m in compatible(observations)},
                conjunctions_decoded_as_never=sum(
                    adaptive(lambda x, ok: ok and x & pair == pair) == 0
                    for pair in conjunctions))


if __name__ == "__main__":
    print(json.dumps(report(), indent=2))
