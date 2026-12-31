from collections import defaultdict
from itertools import permutations
import unittest

from invariants import signature, partial


class Invariants(unittest.TestCase):
    def test_direct_orbits(self):
        # Only 3, 5 and 6 can move on the three-bit cube.
        groups = defaultdict(set)
        for f in permutations(range(8)):
            groups[signature(f)].add(f)
        self.assertEqual(len(groups), 7560)
        for orbit in groups.values():
            f = next(iter(orbit))
            direct = set()
            for a,b,c in permutations((3,5,6)):
                p = (0,1,2,a,4,b,c,7)
                direct.add(tuple(p[f[p.index(x)]] for x in range(8)))
            self.assertEqual(orbit, direct)

    def test_partial(self):
        # Ground truth by grouping completions of every partial graph.
        for n in range(3, 7):
            groups = defaultdict(set)
            for s in permutations(range(n)):
                blocks = set()
                for x in range(n):
                    block = set()
                    while x not in block:
                        block.add(x)
                        x = s[x]
                    blocks.add(frozenset(block))
                for mask in range(1 << n):
                    key = tuple((i,s[i]) for i in range(n) if mask >> i & 1)
                    groups[key].add(frozenset(blocks))
            for key, actual in groups.items():
                closed, paths = partial(n, dict(key))
                self.assertEqual(len(actual), (1,1,2,5,15,52,203)[len(paths)])
                for partition in actual:
                    self.assertTrue(all(frozenset(c) in partition for c in closed))
                    self.assertTrue(all(any(set(p) <= b for b in partition) for p in paths))

    def test_invalid(self):
        with self.assertRaises(ValueError):
            signature([0,0])
        with self.assertRaises(ValueError):
            partial(3,{0:2,1:2})
