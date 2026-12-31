from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations
import json
from pathlib import Path
import unittest
import compound as c


def explicit(p,meters,changes):
    # Enumerate original bytes and changed bytes. Group only by actual readings.
    edges = []
    for block in p:
        bits = [1<<i for i in c.SITES if block>>i&1]
        edges.extend(bits[0]|b for b in bits[1:])
    def read(x,pairs):
        return tuple((x&a).bit_count()%2 for a in pairs)
    ds = [x for x in range(256) if x.bit_count()==changes]
    records = defaultdict(Counter)
    for x in range(256):
        initial = read(x,edges)
        for d in ds:
            records[initial,read(x^d,meters)][x^d] += 1
    wins = Counter()
    count = Counter()
    for q in range(1,256):
        k = q.bit_count()
        for cell in records.values():
            odd = sum(n for x,n in cell.items() if (x&q).bit_count()%2)
            total = sum(cell.values())
            wins[k] += max(odd,total-odd)
            count[k] += total
    even = range(2,9,2)
    assert all(2*wins[k]==count[k] for k in range(1,9,2))
    return {**{str(k):Fraction(wins[k],count[k]) for k in even},
            'even':Fraction(sum(wins[k] for k in even),sum(count[k] for k in even))}


class Compound(unittest.TestCase):
    def test_graphs(self):
        # Recover the partitions independently by closing all four-edge graphs.
        seen = set()
        for edges in combinations(list(combinations(c.SITES,2)),4):
            groups = [1<<i for i in c.SITES]
            for i,j in edges:
                union = groups[i]|groups[j]
                for a in c.SITES:
                    if union>>a&1:
                        groups[a]=union
            if len(set(groups))==4:
                seen.add(tuple(dict.fromkeys(groups)))
        self.assertEqual(len(seen),1701)
        self.assertEqual(seen,set(c.partitions()))
        self.assertEqual(len(list(c.partitions())),len(seen))

    def test_oracle(self):
        shapes = set(c.select()['information'])
        for s in shapes | {c.merge(x) for x in shapes}:
            for d in range(3):
                for active in (False,True):
                    meters = c.detectors(s) if active else []
                    self.assertEqual(c.trial(s,d,active),explicit(c.canonical(s),meters,d))

    def test_followup(self):
        for s in ((5,1,1,1),(2,2,2,2)):
            p = c.canonical(s)
            for mode,meters in [('two', [3,12]), ('shared',
                    [3,5,9,17] if s[0]==5 else [3,12,48,192])]:
                self.assertEqual(c.trial(s,1,mode),explicit(p,meters,1))
            self.assertEqual(c.trial(s,1,'shared')['even'],Fraction(71,127))

    def test_invariant(self):
        for s in c.select()['information']:
            self.assertEqual(c.trial(s,0,False)['even'],Fraction(71,127))
            self.assertEqual(c.trial(c.merge(s),0,True)['even'],Fraction(79,127))
        self.assertEqual(c.average(c.select()['composition'],1,False)['even'],
                         c.average(c.select()['monitors'],1,False)['even'])

    def test_replay(self):
        self.assertEqual(c.report(),json.loads(Path(__file__).with_name('compound.json').read_text()))
