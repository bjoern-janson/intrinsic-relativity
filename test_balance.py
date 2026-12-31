from itertools import product
import json
from pathlib import Path
import unittest

import balance as b


class BalanceTests(unittest.TestCase):
    def test_oracle(self):
        # Independent endpoint calculation by descending exact potential.
        states = list(product((0, 1), repeat=4))
        for costs, m, bonus, k in product(product(range(1, 4), repeat=4),
                                           range(5), range(6), range(1, 5)):
            w = b.analyze(costs, m, bonus, k)
            def value(x):
                return m*sum(x) + bonus*int(sum(x) >= k)

            def potential(x):
                return value(x) - sum(c*d for c, d in zip(costs, x))

            ends = {}
            for x in sorted(states, key=potential, reverse=True):
                i = sum(d << j for j, d in enumerate(x))
                targets = [x[:j] + (1-x[j],) + x[j+1:] for j in range(4)]
                successors = [y for y in targets if potential(y) > potential(x)]
                ends[x] = set().union(*(ends[y] for y in successors)) or {i}
                self.assertEqual(ends[x], w["ends"][i])
                good = sum(x) >= k and all(value(x) > c*d for c,d in zip(costs,x))
                self.assertEqual(i in w["good"], good)
                # With own action fixed all other contributions weakly help.
                best = all(value(x)-c*d == max(4*m+bonus-c, 3*m+bonus*(k<=3))
                           for c,d in zip(costs,x))
                self.assertEqual(i in w["absolute"], good and best)
            cheap = sum(c < m for c in costs)
            possible = cheap >= k-1 and sum(c < m+bonus for c in costs) >= k
            self.assertEqual(bool(w["ends"][0] & w["stable"]), possible)
            self.assertEqual(w["ends"][0] <= w["stable"], possible)

    def test_examples(self):
        w = b.analyze([2]*4, 0, 4, 4)
        self.assertEqual(w["absolute"], {15})
        self.assertEqual(w["ends"][7], {0, 15})
        self.assertFalse(w["robust"])
        w = b.analyze([2]*4, 0, 4, 1)
        self.assertEqual(w["robust"], {1, 2, 4, 8})
        self.assertFalse(w["exact"])

    def test_artifact(self):
        self.assertEqual(json.loads(json.dumps(b.census())),
                         json.loads(Path(__file__).with_name("balance.json").read_text()))
