"""02. One static constraint per host link. Index zero is the level we inspect."""
from collections import Counter
from itertools import product

from eye import census

RULES = tuple(rule for rule, _ in census())


def trace(links, outer):
    """Propagate a proposed outer value inward. Return values inner first."""
    values = [outer]
    for rule in reversed(links):
        values.append(rule[values[-1]])
    return tuple(reversed(values))


def open_paths(links):
    return tuple(trace(links, bit) for bit in (0, 1))


def loops(links):
    """Identify the outer boundary with level zero, counting a named origin."""
    if not links:
        raise ValueError("a loop needs at least one link")
    return tuple(path[:-1] for path in open_paths(links) if path[0] == path[-1])


def census_by_depth(depth):
    counts = Counter()
    for links in product(RULES, repeat=depth):
        outputs = {path[0] for path in open_paths(links)}
        counts[len(outputs), len(loops(links))] += 1
    return counts


if __name__ == "__main__":
    print("links   forced/1 fixed  free/2 fixed   free/0 fixed")
    for n in range(1, 7):
        row = census_by_depth(n)
        print(f"{n:5} {row[1, 1]:15} {row[2, 2]:14} {row[2, 0]:14}")
