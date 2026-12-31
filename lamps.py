"""Finite experiment. Python 3.10+, standard library. Run python3 lamps.py."""
import json
from itertools import combinations
from collections import Counter
from math import log2, comb, isclose
from functools import lru_cache


@lru_cache(None)
def apparatus(n):
    # Bit x of each mask is the answer in world x.
    lamps = [sum(((x >> i) & 1) << x for x in range(2**n)) for i in range(n)]
    pairs = {e: lamps[e[0]] ^ lamps[e[1]] for e in combinations(range(n), 2)}
    return lamps, pairs


def enumerate_worlds(n, probes):
    lamps, pairs = apparatus(n)
    cells = [(1 << (2**n)) - 1]
    for e in probes:
        mask = pairs[e]
        cells = [part for c in cells for part in (c & mask, c & ~mask) if part]
    sizes = {c.bit_count() for c in cells}
    if len(sizes) != 1:
        raise ValueError("Unexpected unequal posterior sizes")
    size = sizes.pop()
    def losses(mask):
        # Choose the more likely outcome. Either action works equally well on a tie.
        counts = ((mask & c).bit_count() for c in cells)
        return [min(t, size-t) for t in counts]
    for mask in lamps:
        assert set(losses(mask)) == {size//2}
    errors = {e: sum(losses(mask)) for e, mask in pairs.items()}
    assert set(errors.values()) <= {0, 2**(n-1)}
    guaranteed = {e for e, v in errors.items() if not v}
    return len(cells), guaranteed, 1-sum(errors.values())/(2**n*len(pairs))


def theory(n, probes):
    groups = [{i} for i in range(n)]
    for i, j in probes:
        a, b = [next(g for g in groups if v in g) for v in (i, j)]
        if a is not b:
            groups.remove(b)
            a.update(b)
    return 2**(n-len(groups)), {e for g in groups for e in combinations(sorted(g), 2)}


def designs(k):
    return {'chain':tuple((i,i+1) for i in range(k)),
            'matching':tuple((2*i,2*i+1) for i in range(k))}


def measure(n, probes):
    count, known, win = enumerate_worlds(n, probes)
    assert (count, known) == theory(n, probes)
    rate = len(known)/comb(n, 2)
    assert isclose(win, (1+rate)/2)
    return dict(probes=probes, transcripts=count, remaining_worlds=2**n//count,
                probe_ppl=count**(1/len(probes)), lamp_ppl=2,
                joint_bits=n-log2(count), guaranteed=len(known),
                target_count=comb(n, 2), extra=len(known)-len(probes),
                pair_ppl=2**(1-rate), win=win)


def census(n, k):
    hist = Counter()
    for probes in combinations(apparatus(n)[1], k):
        d = measure(n, probes)
        hist[d['transcripts'], d['guaranteed']] += 1
    assert sum(hist.values()) == comb(comb(n,2),k)
    return [dict(transcripts=t, guaranteed=g, designs=v) for (t,g),v in sorted(hist.items())]


def report():
    rows = {}
    for k in (2,3,4):
        rows[str(k)] = {name:measure(2*k, p) for name,p in designs(k).items()}
    # Same labeled vertex degrees, same number of probes, identical one-site cost.
    equal = [((3,0),(0,1),(1,2),(2,4),(5,6)), ((3,0),(0,1),(1,4),(5,2),(2,6))]
    equal = [tuple(tuple(sorted(e)) for e in probes) for probes in equal]
    assert Counter(sum(equal[0],())) == Counter(sum(equal[1],()))
    # Fixed pair (4,5) becomes the entire target distribution.
    reversal = {name: 1 if (4,5) in enumerate_worlds(6,p)[1] else 0.5
                for name,p in designs(3).items()}
    # Extra charge of 1 per endpoint use after its first. Budget 3.
    cost = {}
    for name,p in designs(3).items():
        price = lambda q: 3*len(q)-len(set(sum(q,())))
        q = max((p[:i] for i in range(1,4) if price(p[:i]) <= 3),key=len)
        cost[name] = dict(price=price(q), **measure(6,q))
    return dict(fixed_designs=rows, census={str(n):census(n,n//2) for n in (4,6,8)},
                same_degrees=[measure(8,p) for p in equal],
                target_45=reversal, reuse_surcharge=cost)


if __name__ == '__main__':
    print(json.dumps(report(),indent=2))
