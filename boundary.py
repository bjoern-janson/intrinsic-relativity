"""04. Exact single-flip responses, with bit 0 as the rightmost coordinate."""
from collections import Counter
from itertools import product


def step_power(rule, steps):
    result = tuple(range(len(rule)))
    for _ in range(steps):
        result = tuple(rule[x] for x in result)
    return result


def responses(rule, state):
    """Row i is the output difference caused by flipping only coordinate i."""
    return tuple(rule[state] ^ rule[state ^ (1 << i)]
                 for i in range(len(rule).bit_length() - 1))


def components(rows):
    """All internally strongly connected subsets with at least two members."""
    result = []
    for mask in range(1, 1 << len(rows)):
        if mask.bit_count() < 2:
            continue
        members = [i for i in range(len(rows)) if mask & (1 << i)]
        for i in members:
            seen = 1 << i
            while True:
                more = seen
                for j in members:
                    if seen & (1 << j):
                        more |= rows[j] & mask
                if more == seen:
                    break
                seen = more
            if seen != mask:
                break
        else:
            result.append(mask)
    return tuple(result)


def eligible(rows):
    """Count reciprocal pairs inside a strongly connected triple, or -1."""
    sets = components(rows)
    return len(sets) - 1 if 7 in sets else -1


def pair_census():
    # 00 -> 11 -> 00. The two other rows are unconstrained.
    counts = Counter()
    for a, b in product(range(4), repeat=2):
        rule = (3, a, b, 0)
        flags = []
        for h in (1, 2):
            f = step_power(rule, h)
            # Each direction may have a different witness state.
            left, right = zip(*(responses(f, x) for x in range(4)))
            flags.append(any(r & 2 for r in left) and any(r & 1 for r in right))
        counts[tuple(flags)] += 1
    return counts


def make_rule(before, after):
    """Invert the two local flip tables on the 000 -> 111 -> 111 baseline."""
    rule = [7] * 8
    for x, rows in ((0, before), (7, after)):
        for i, row in enumerate(rows):
            rule[x ^ (1 << i)] = 7 ^ row
    return tuple(rule)


def triple_census():
    # Each three-row response table occurs exactly once at each phase
    # per choice of the opposite phase. See BOUNDARY.md for the bijection.
    hist = Counter(eligible(rows) for rows in product(range(8), repeat=3))
    return dict(sorted(hist.items()))


def nested_rules():
    groups = {k: [] for k in (0, 1)}
    for rows in product(range(8), repeat=3):
        count = eligible(rows)
        if count in groups:
            groups[count].append(rows)
    for before, after in product(groups[0], groups[1]):
        yield make_rule(before, after)


def stride_census(steps):
    counts = Counter()
    for f in nested_rules():
        pair, whole = components(responses(f, 7))
        later = components(responses(step_power(f, steps), 7))
        counts[pair in later, whole in later] += 1
    return counts


def probe(kind, write):
    """Read the pair immediately after writing, then after a common clock tick."""
    if write not in range(4):
        raise ValueError(write)
    if kind == 'alias':
        return (3, 0) if write else (0, 3)
    if kind == 'independent':
        return write, write ^ 3
    if kind == 'clock':
        return write, 3
    if kind == 'swap':
        return write, (0, 2, 1, 3)[write] ^ 3
    if kind == 'nand':
        return write, 0 if write == 3 else 3
    raise ValueError(kind)


if __name__ == "__main__":
    for kind in ('alias', 'independent', 'clock', 'swap', 'nand'):
        print(kind, [tuple(format(x, '02b') for x in probe(kind, flip))
                     for flip in range(4)])
    print('Mutual dependence at strides (1, 2):', dict(pair_census()))
    hist = triple_census()
    print('Pairs inside triple (-1 = triple fails):', hist)
    print('Zero to exactly one pair, triple retained:', hist[0]*hist[1])
    for stride in (1, 2, 3, 4):
        print('Stride', stride, '(original pair, whole):', dict(stride_census(stride)))
    example = make_rule((2, 4, 1), (2, 5, 1))
    print('Example outputs in state order:', example)
    for h in range(1, 5):
        rows = responses(step_power(example, h), 7)
        print('Example stride', h, 'response masks', rows, 'subsets', components(rows))
