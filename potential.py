"""Finite comparison networks. Only new measurements are charged."""
from itertools import combinations
from math import comb
from functools import lru_cache
from collections import Counter
import json


def profiles(n, cap=None):
    if n == 0:
        yield ()
    for i in range(min(n,cap or n),0,-1):
        for rest in profiles(n-i,i):
            yield (i,)+rest


@lru_cache(None)
def distribution(s,m):
    # Coefficient counts by (selected lamps, components touched).
    table = {(0,0):1}
    for size in s:
        new = Counter()
        for (used,r),count in table.items():
            for j in range(min(m-used,size)+1):
                new[used+j,r+int(j>0)] += count*comb(size,j)
        table = new
    return tuple(table[m,r] for r in range(1,m+1))


@lru_cache(None)
def scores(s,m):
    hist = distribution(s,m)
    n = sum(s)
    total = comb(n,m)
    curve = [sum(hist[:b+1]) for b in range(m)]
    saved = sum((m-1-b)*v for b,v in enumerate(hist))
    assert sum(hist)==total and sum(curve[:-1])==saved
    assert saved == (m-len(s))*total + sum(comb(n-i,m) for i in s)
    gains = [comb(a+b,m)-comb(a,m)-comb(b,m) for a,b in combinations(s,2)]
    best = max(gains,default=0)
    return dict(sizes=s, bits=n-len(s), m=m, total=total, curve=curve,
                saved_total=saved, best_gain=best, after=curve[0]+best)


def frontier(s):
    """Guaranteed pair counts after b optimal measurements before the goal."""
    a = sorted(s, reverse=True)
    total = sum(comb(x,2) for x in a)
    out = [total]
    prefix = a[0]
    for x in a[1:]:
        total += prefix*x
        out.append(total)
        prefix += x
    return tuple(out)


def recover(n, curve):
    """Decode a valid exact unsaturated-to-saturated count curve (stop at first saturation)."""
    from math import isqrt
    if n < 1 or not curve or curve[-1] != comb(n,2):
        raise ValueError("Incomplete curve")
    size = n
    tail = []
    for i in range(len(curve)-1,0,-1):
        gap = curve[i]-curve[i-1]
        if gap <= 0 or 4*gap > size*size:
            raise ValueError("Invalid gain")
        x = (size-isqrt(size*size-4*gap))//2
        tail.append(x)
        size -= x
    s = (size,*reversed(tail))
    if tuple(sorted(s,reverse=True))!=s or frontier(s)!=tuple(curve):
        raise ValueError("No matching profile")
    return s


def search(limit=12):
    first = {}
    counts = Counter()
    for n in range(2,limit+1):
        shapes=list(profiles(n))
        counts['profiles']+=len(shapes)
        for s in shapes:
            assert recover(n,frontier(s))==s
            counts['reconstructed']+=1
        for m in range(2,n+1):
            rows=[scores(s,m) for s in shapes]
            counts['profile_goals']+=len(rows)
            for x,y in combinations(rows,2):
                if x['bits']!=y['bits']:
                    continue
                counts['matched_pairs']+=1
                a,b=sorted((x,y),key=lambda d:d['curve'][0],reverse=True)
                def keep(name):
                    counts[name]+=1
                    first.setdefault(name,(a,b))
                if a['curve'][0]>b['curve'][0]:
                    if a['saved_total']<b['saved_total']:keep('reach_vs_savings')
                    if a['best_gain']<b['best_gain']:keep('reach_vs_gain')
                    if a['after']<b['after']:keep('overtake')
                    if m==2 and a['after']<b['after']:keep('pair_overtake')
                    if any(i<j for i,j in zip(a['curve'],b['curve'])):keep('budget_cross')
                if a['curve']==b['curve'] and a['best_gain']!=b['best_gain']:
                    keep('matched_curve')
                    if m==2:keep('matched_pair_curve')
    return dict(max_n=limit,counts=counts,first=first)


if __name__=='__main__':
    print(json.dumps(search(),indent=2))
