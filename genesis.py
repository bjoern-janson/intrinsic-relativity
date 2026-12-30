"""03. Sensitivity after an insensitive start, with one fixed transition rule."""
from collections import Counter
from itertools import product

from eye import sensitive


def rules(size):
    """Row s lists the two next states under probes 0 and 1."""
    rows = tuple(product(range(size), repeat=2))
    yield from product(rows, repeat=size)


def reachable(rule, start):
    """All states accessible under any finite continuation, including empty."""
    found = {start}
    pending = [start]
    while pending:
        for dest in rule[pending.pop()]:
            if dest not in found:
                found.add(dest)
                pending.append(dest)
    return found


def classify(rule):
    if sensitive(rule[0]):
        return "already"
    # Before onset both probes give the same successor. Repetition traps us.
    state = 0
    visited = set()
    while not sensitive(rule[state]):
        if state in visited:
            return "never"
        visited.add(state)
        state = rule[state][0]
    if all(sensitive(rule[s]) for s in reachable(rule, state)):
        return "sustained"
    return "can lose"


def census(size):
    return Counter(map(classify, rules(size)))


if __name__ == "__main__":
    print("states   total   already   never   can lose   sustained")
    for n in range(1, 4):
        c = census(n)
        print(f"{n:6} {sum(c.values()):7} {c['already']:9} {c['never']:7}"
              f" {c['can lose']:10} {c['sustained']:11}")
