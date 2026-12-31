"""Independent checks for finite control. No graph formula in the world oracle."""
import unittest
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations
from pathlib import Path
import json
from potential import search, scores, distribution, profiles


def forest(sizes):
    start=0
    probes=[]
    for size in sizes:
        probes.extend((start,i) for i in range(start+1,start+size))
        start+=size
    return probes


def observe(x,i,j):
    return ((x >> i) & 1) != ((x >> j) & 1)


def worlds(n,probes):
    groups=defaultdict(list)
    for x in range(1<<n):
        groups[tuple(observe(x,*e) for e in probes)].append(x)
    return list(groups.values())


def solves(states,target):
    # A common toggle mask works iff all target strings are equal up to global reversal.
    mask=sum(1<<i for i in target)
    return all(((x ^ states[0]) & mask) in (0,mask) for x in states)


def minimax(n,states,targets):
    # Enumerate all binary tests of pairs on the actual surviving world list.
    splits={sum(1<<l for l,x in enumerate(states) if observe(x,*pair))
            for pair in combinations(range(n),2)}
    full=(1<<len(states))-1
    for target in targets:
        mask=sum(1<<i for i in target)
        # Group worlds by which physical toggle patterns actually succeed.
        by_action=defaultdict(int)
        for i,x in enumerate(states):
            by_action[x&mask] |= 1<<i
            by_action[(~x)&mask] |= 1<<i
        actions=set(by_action.values())
        @lru_cache(None)
        def depth(cell):
            if any(cell & a == cell for a in actions):
                return 0
            return 1+min(max(depth(cell & p),depth(cell & ~p))
                         for p in splits if 0 < (cell & p) < cell)
        yield depth(full)


class Checks(unittest.TestCase):
    def test_exact_census(self):
        d=search()
        self.assertEqual(json.loads(json.dumps(d)),json.loads(Path(__file__).with_name('potential.json').read_text()))
        self.assertEqual(d['counts']['matched_pairs'],7557)
        self.assertEqual(d['counts']['matched_curve'],13)
        self.assertEqual(d['counts']['reach_vs_savings'],79)

    def test_all_subsets_and_bridges(self):
        for n in range(2,13):
            for s in profiles(n):
                ids=[i for i,a in enumerate(s) for _ in range(a)]
                for m in range(2,n+1):
                    hist=Counter()
                    bridges=Counter()
                    for t in combinations(ids,m):
                        used=set(t)
                        hist[len(used)]+=1
                        if len(used)==2:
                            bridges[frozenset(used)]+=1
                    self.assertEqual(tuple(hist[i] for i in range(1,m+1)),distribution(s,m))
                    self.assertEqual(max(bridges.values(),default=0),scores(s,m)['best_gain'])

    def test_nine_lamps_all_records(self):
        for s in [(5,2,2),(4,4,1)]:
            records=worlds(9,forest(s))
            self.assertEqual(len(records),64)
            for record in records:
                self.assertEqual(len(record),8)
                for m in (2,3):
                    goals=list(combinations(range(9),m))
                    depths=list(minimax(9,record,goals))
                    self.assertEqual([depths.count(i) for i in range(m)],list(distribution(s,m)))
                    groups=set()
                    for e in combinations(range(9),2):
                        pos=tuple(x for x in record if observe(x,*e))
                        neg=tuple(x for x in record if not observe(x,*e))
                        if pos and neg:
                            groups.add((pos,neg))
                    best=max(sum(all(solves(cell,t) for cell in pair) for t in goals) for pair in groups)
                    self.assertEqual(best,scores(s,m)['after'])

    def test_labeled_forests(self):
        for n in range(2,7):
            edges=list(combinations(range(n),2))
            for k in range(n):
                for probes in combinations(edges,k):
                    records=worlds(n,probes)
                    if len(records)!=2**k:
                        continue
                    # Independent connectivity determination by walking the edge list.
                    remaining=set(range(n))
                    sizes=[]
                    while remaining:
                        g={min(remaining)}
                        for _ in range(n):
                            for i,j in probes:
                                if i in g or j in g:
                                    g.update([i,j])
                        remaining-=g
                        sizes.append(len(g))
                    for m in range(2,n+1):
                        observed=sum(solves(records[0],t) for t in combinations(range(n),m))
                        self.assertEqual(observed,scores(tuple(sizes),m)['curve'][0])

    def test_scaled_family(self):
        for t in range(1,21):
            a,b=(scores(tuple(t*i for i in s),2) for s in [(5,2,2),(4,4,1)])
            self.assertEqual(a['curve'],b['curve'])
            self.assertEqual(b['after']-a['after'],6*t*t)


if __name__=='__main__':
    unittest.main()
