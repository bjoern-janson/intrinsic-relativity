"""06. Reversible observer frames and the cost of aligning physical channels."""
from collections import Counter
from itertools import permutations
import json

from boundary import components, eligible, responses, step_power


def inverse(p):
    back = [0] * len(p)
    for i, j in enumerate(p):
        back[j] = i
    return tuple(back)


def display(sigma):
    """Physical to visible coordinates. Hide the permutation on the upper shell."""
    n = len(sigma)
    if n < 3 or sorted(sigma) != list(range(n)):
        raise ValueError("need a permutation of at least three coordinates")
    full = (1 << n) - 1
    code = list(range(full + 1))
    for i, j in enumerate(sigma):
        code[full ^ (1 << j)] = full ^ (1 << i)
    return tuple(code)


def physical(code):
    """Decode after complementing the displayed state."""
    full = len(code) - 1
    back = inverse(code)
    return tuple(back[full ^ value] for value in code)


def groups(rows):
    """For permutation responses, add singleton cycles to Study 04's groups."""
    if sorted(rows) != [1 << i for i in range(len(rows))]:
        raise ValueError("response is not a permutation")
    fixed = [row for i, row in enumerate(rows) if row == 1 << i]
    return tuple(sorted(components(rows) + tuple(fixed)))


def anchor_readout(code, mask):
    """External calibration: physical distances from one known reference
    state to each displayed one-hole state. Return one vector, in label order.
    """
    full = len(code) - 1
    back = inverse(code)
    return tuple((mask ^ back[full ^ (1 << i)]).bit_count()
                 for i in range(full.bit_length()))


def calibrate(n, read):
    """Each mask selects one digit of the physical coordinate index."""
    result = [0] * n
    for bit in range((n - 1).bit_length()):
        anchor = sum(1 << i for i in range(n) if (i >> bit) & 1)
        low = n - anchor.bit_count() - 1
        for i, distance in enumerate(read(anchor)):
            if distance not in (low, low + 2):
                raise ValueError("distance inconsistent with a one-hole state")
            if distance == low + 2:
                result[i] |= 1 << bit
    if sorted(result) != list(range(n)):
        raise ValueError("calibration did not separate the channels")
    return tuple(result)


def single_calibration(n, read):
    """Query n-1 physical flips from all ones. Infer the final match."""
    full = (1 << n) - 1
    result = [-1] * n
    for j in range(n - 1):
        gap = full ^ read(j)
        if gap.bit_count() != 1 or gap > full:
            raise ValueError("expected one missing bit")
        i = gap.bit_length() - 1
        if result[i] != -1:
            raise ValueError("duplicate match")
        result[i] = j
    result[result.index(-1)] = n - 1
    return tuple(result)


def reversible_control():
    """Replace 000 -> 111 -> 111 in 05 with the reversible 000 <-> 111."""
    keep = []
    for middle in permutations(range(1, 7)):
        f = (7,) + middle + (0,)
        if (eligible(responses(f, 0)), eligible(responses(f, 7))) == (0, 1):
            keep.append(f)
    return dict(qualifying_rules=len(keep),
                distinct_squares=len({step_power(f, 2) for f in keep}),
                periods=sorted({next(h for h in range(1, 61)
                                     if step_power(f, h) == tuple(range(8)))
                                for f in keep}))


def census(n):
    counts = Counter()
    partitions = set()
    for sigma in permutations(range(n)):
        code = display(sigma)
        rule = physical(code)
        partition = groups(responses(rule, 0))
        partitions.add(partition)
        counts[len(partition)] += 1
        full = (1 << n) - 1
        if single_calibration(n, lambda j: code[full ^ (1 << j)]) != sigma:
            raise AssertionError("individual flip calibration failed")
        if calibrate(n, lambda a: anchor_readout(code, a)) != sigma:
            raise AssertionError("calibration failed")
    return dict(bits=n, frames=sum(counts.values()), partitions=len(partitions),
                single_cycle=counts[1], single_flips=n - 1, references=(n - 1).bit_length())


def report():
    return dict(control=reversible_control(), census=[census(n) for n in range(3, 8)])


if __name__ == "__main__":
    print(json.dumps(report(), indent=2))
