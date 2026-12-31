"""Reversible rules under weight-preserving displays fixing singletons."""
from itertools import permutations
import json


def signature(rule):
    """Multiset of directed cycles with state colors, modulo rotation."""
    if sorted(rule) != list(range(len(rule))) or len(rule).bit_count() != 1:
        raise ValueError("expected a permutation on a Boolean cube")
    seen = set()
    cycles = []
    for x in range(len(rule)):
        if x in seen:
            continue
        colors = []
        while x not in seen:
            seen.add(x)
            colors.append(-x if x.bit_count() == 1 else x.bit_count())
            x = rule[x]
        cycles.append(min(tuple(colors[i:] + colors[:i]) for i in range(len(colors))))
    return tuple(sorted(cycles))


def partial(n, arrows):
    """Return forced blocks and paths whose blocks can still merge."""
    unused = set(range(n))
    if not (set(arrows) | set(arrows.values())) <= unused or len(set(arrows.values())) != len(arrows):
        raise ValueError("expected a partial injection")
    paths, closed = [], []
    for x in sorted(unused - set(arrows.values())):
        block = []
        while x in unused:
            unused.remove(x)
            block.append(x)
            if x not in arrows:
                break
            x = arrows[x]
        paths.append(tuple(block))
    while unused:
        x = min(unused)
        block = []
        while x in unused:
            unused.remove(x)
            block.append(x)
            x = arrows[x]
        closed.append(tuple(block))
    return closed, paths


def census():
    from frames import display, physical
    return dict(cube3_classes=len({signature(p) for p in permutations(range(8))}),
                family_classes={str(n): len({signature(physical(display(s)))
                                            for s in permutations(range(n))})
                                for n in range(3, 8)})


if __name__ == "__main__":
    print(json.dumps(census(), indent=2))
