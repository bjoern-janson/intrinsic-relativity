"""Exploratory follow-up. Tune separately and compare on fresh seeds."""
import json
from itertools import product
from spin import np, data, evaluate, features


def sweep():
    modes = ("spin", "normalized", "product", "uncoupled", "no_rotation")
    def options(mode):
        if mode == "product":
            return product([1], [1.], [.001, .01, .1])
        return product([1, 2, 4], [.5, 1., 2.], [.001, .01, .1])

    results = {}
    for mode in modes:
        grid = list(options(mode))
        totals = dict.fromkeys(grid, 0)
        for seed in range(32, 48):
            cues, y = data(seed)
            cache = {}
            for loops, gain, ridge in grid:
                if (loops, gain) not in cache:
                    cache[loops, gain] = features(cues, seed, mode, loops, gain)
                totals[loops, gain, ridge] += evaluate(cache[loops, gain], y, ridge)[3]
        chosen = max(totals, key=totals.get)
        loops, gain, ridge = chosen
        scores = []
        for seed in range(48, 80):
            cues, y = data(seed)
            scores.append(evaluate(features(cues, seed, mode, loops, gain), y, ridge))
        results[mode] = dict(chosen=chosen, validation=[[*k,v] for k,v in totals.items()],
                             test=scores)
    return results


if __name__ == "__main__":
    print(json.dumps(sweep(), separators=(",", ":")))
