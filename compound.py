"""Study 25: exact transfer of four parity measurements on eight lamps."""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
import json

N = 8
SITES = range(N)
RING = [((1<<i)|(1<<((i+1)%N))) for i in SITES]
OPPOSITE = [(1<<i)|(1<<(i+4)) for i in range(4)]
POLICIES = ('information','prediction','control','composition','next','monitors')


def partitions(i=0, blocks=()):
    if len(blocks)>4 or len(blocks)+N-i<4:
        return
    if i == N:
        yield blocks
        return
    for j,x in enumerate(blocks):
        yield from partitions(i+1,blocks[:j]+(x|(1<<i),)+blocks[j+1:])
    yield from partitions(i+1,blocks+(1<<i,))


def shape(p):
    return tuple(sorted((x.bit_count() for x in p),reverse=True))


def knows(p, q):
    return all((x&q).bit_count()%2==0 for x in p)


def criteria(p):
    sizes = shape(p)
    return (N-len(p), sum(knows(p,q) for q in RING),
            sum(knows(p,q) for q in OPPOSITE),
            sum(n*(n-1)//2 for n in sizes), sizes[0]*sizes[1],
            sum(n//2 for n in sizes))


def select():
    scored = [(shape(p),criteria(p)) for p in partitions()]
    return {name:Counter(s for s,c in scored if c[j]==top)
            for j,name in enumerate(POLICIES)
            for top in [max(c[j] for _,c in scored)]}


def canonical(s):
    i = 0
    out = []
    for n in s:
        out.append(((1<<n)-1)<<i)
        i += n
    return tuple(out)


def detectors(s):
    out = []
    i = 0
    for n in s:
        out.extend(3<<j for j in range(i,i+n-1,2))
        i += n
    return out


@lru_cache(None)
def trial(s, changes, active):
    p = canonical(s)
    meters = detectors(s) if active else []
    if active == 'two':
        meters = meters[:2]
    if active == 'shared':
        meters = []
        for block in p:
            nodes = [1<<i for i in SITES if block>>i&1]
            meters.extend(nodes[0]|b for b in nodes[1:])
    ds = [x for x in range(256) if x.bit_count()==changes]
    signals = [tuple((m&d).bit_count()%2 for m in meters) for d in ds]
    totals = Counter()
    wins = Counter()
    for q in range(1,256):
        k = q.bit_count()
        totals[k] += 2*len(ds)
        if not knows(p,q):
            wins[k] += len(ds)
            continue
        votes = Counter()
        for d,signal in zip(ds,signals):
            votes[signal] += 1-2*((q&d).bit_count()%2)
        wins[k] += len(ds)+sum(map(abs,votes.values()))
    even = range(2,9,2)
    result = {str(k):Fraction(wins[k],totals[k]) for k in even}
    result['even'] = Fraction(sum(wins[k] for k in even),sum(totals[k] for k in even))
    assert all(2*wins[k]==totals[k] for k in range(1,9,2))
    return result


def merge(s):
    return (s[0]+s[1],)+s[2:]


def average(mix, changes, active, extra=False):
    return {k:sum(n*trial(merge(s) if extra else s,changes,active)[k]
                  for s,n in mix.items())/sum(mix.values())
            for k in ('2','4','6','8','even')}


def report():
    result = {}
    for name,mix in select().items():
        result[name] = dict(shapes={''.join(map(str,s)):n for s,n in sorted(mix.items())})
        for extra in (False,True):
            for changes in range(3):
                for active in (False,True):
                    key = f'{4+extra} probes, {changes} changes, meters {int(active)}'
                    result[name][key] = {k:str(v) for k,v in average(mix,changes,active,extra).items()}
    result["followup"] = {}
    for s in ((5,1,1,1),(2,2,2,2)):
        for mode in ('two','shared'):
            result["followup"][str(s)+" "+mode] = {
                k:str(v) for k,v in trial(s,1,mode).items()}
    return result


if __name__ == '__main__':
    print(json.dumps(report(),indent=2))
