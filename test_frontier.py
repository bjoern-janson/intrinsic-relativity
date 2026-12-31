from functools import lru_cache
from itertools import combinations
from math import comb
import unittest
from potential import profiles, frontier, recover


@lru_cache(None)
def all_mergers(s):
    # Optimize each budget separately, trying every possible first join.
    current=sum(comb(a,2) for a in s)
    if len(s)==1:
        return (current,)
    options=[]
    for i,j in combinations(range(len(s)),2):
        new=[x for k,x in enumerate(s) if k not in (i,j)]+[s[i]+s[j]]
        options.append(all_mergers(tuple(sorted(new,reverse=True))))
    return (current, *(max(row) for row in zip(*options)))


class Frontier(unittest.TestCase):
    def test_inverse_and_optimality(self):
        for n in range(2,21):
            for s in profiles(n):
                observed=all_mergers(s)
                self.assertEqual(observed,frontier(s))
                self.assertEqual(s,recover(n,observed))

    def test_bad_curves(self):
        for c in [(),(12,22),(12,22,36,36),(12,23,36),(13,22,36)]:
            with self.assertRaises(ValueError):
                recover(9,c)
