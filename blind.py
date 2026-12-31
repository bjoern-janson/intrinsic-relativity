"""Study 22. Finite classical copying channels, site zero at the low bit."""
from collections import Counter
import json

X = range(256)


def site(x, i, n=8):
    return (x >> (i % n)) & 1


def local(rule, x, n=8):
    y = 0
    for i in range(n):
        k = 4*site(x, i-1, n) + 2*site(x, i, n) + site(x, i+1, n)
        y |= ((rule >> k) & 1) << i
    return y


def contact(x, mode):
    """Return original after contact, blank target after contact, relay."""
    a, b, m = x, 0, 0
    for i in range(8):
        mask = 1 << i
        if mode == "direct":
            b ^= a & mask
        elif mode == "relay":
            m ^= a & mask
            b ^= m & mask
            m ^= a & mask
        elif mode == "move":
            a ^= b & mask
            b ^= a & mask
            a ^= b & mask
        elif mode != "none":
            raise ValueError(mode)
    return a, b, m


def edges(x):
    return sum((site(x,i) ^ site(x,i+1)) << i for i in range(8))


def normalized(x):
    # Propagate the first bit down a line using neighboring relays.
    return x ^ (255 * site(x,0))


def recovers(mapping, target):
    decoder = {}
    return all(decoder.setdefault(y, target(x)) == target(x)
               for x, y in enumerate(mapping))


def metrics(mapping):
    child = [mapping[y] for y in mapping]
    return dict(records=len(set(mapping)),
                exact=sum(x == y for x,y in enumerate(mapping)),
                same_behavior=sum(edges(x) == edges(y) for x,y in enumerate(mapping)),
                behavior_decodable=recovers(mapping, edges),
                distinct_children=len(set(child)),
                child_matches_parent=sum(a == b for a,b in zip(mapping, child)),
                child_matches_source=sum(i == y for i,y in enumerate(child)))


def lineage(mapping):
    y = list(X)
    out = {}
    for step in range(1,101):
        y = [mapping[v] for v in y]
        if step <= 8 or step == 100:
            out[str(step)] = [len(set(y)), sum(i == v for i,v in enumerate(y)),
                              sum(edges(i) == edges(v) for i,v in enumerate(y))]
    return out


def audit(mapping):
    # All source/target site pairs under the uniform source distribution.
    independent = 0
    causal = []
    for i in range(8):
        causal.append([])
        for j in range(8):
            ones = [sum(site(mapping[x],j) for x in X if site(x,i)==v)
                    for v in (0,1)]
            independent += ones[0] == ones[1]
            if any(site(mapping[x],j) != site(mapping[x ^ (1<<i)],j) for x in X):
                causal[-1].append(j)
    # Which subsets of the output suffice to recover input site 0?
    masks = [m for m in X if recovers([y & m for y in mapping],lambda x:x&1)]
    size = min((m.bit_count() for m in masks), default=None)
    return dict(independent_pairs=independent, causal_targets=causal,
                min_sites=size, smallest_masks=[m for m in masks if m.bit_count()==size])


def report():
    maps = {r:[local(r,x) for x in X] for r in X}
    census = {r:metrics(m) for r,m in maps.items()}
    modes = {}
    for name in ("none","direct","relay","move"):
        a,b,m = zip(*(contact(x,name) for x in X))
        modes[name] = dict(metrics(b), source_unchanged=sum(x==y for x,y in enumerate(a)),
                           final_relay_values=sorted(set(m)))
    selected = {str(r):maps[r] for r in (0,51,60,150,170,204)}
    selected["normalized"] = [normalized(x) for x in X]
    return dict(contacts=modes, reversible=[r for r in X if census[r]["records"]==256],
                behavior_readable=[r for r in X if census[r]["behavior_decodable"]],
                behavior_unchanged=[r for r in X if census[r]["same_behavior"]==256],
                distinct_counts=dict(sorted(Counter(v["records"] for v in census.values()).items())),
                rule150_sizes={n:len({local(150,x,n) for x in range(1<<n)}) for n in range(3,13)},
                examples={r:dict(metrics(m), audit=audit(m), generations=lineage(m))
                          for r,m in selected.items()})


if __name__ == "__main__":
    print(json.dumps(report(),indent=2))
