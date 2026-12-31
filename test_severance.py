import json
from itertools import product
from pathlib import Path
import unittest

import severance as s


class Tests(unittest.TestCase):
    def test_histories_and_extinction(self):
        for bits in product((0, 1), repeat=6):
            for mode in ("match", "action"):
                a = s.train((bits,), mode)
                count = max(0, 3 * sum(bits) - 6)
                for step in range(count + 1):
                    self.assertIsNone(a.send(0, 1, gate=0))
                    x = a.send(0, 1)
                    if step == count:
                        self.assertIsNone(x)
                    else:
                        self.assertEqual(x, int(mode == "match"))
                        a.observe(0, x, 1, -1)

    def test_independent_weights(self):
        d = s.report()
        self.assertEqual(d["denominator"], 4**18)
        # Uniform four-sided draws, explicit paths instead of binomial grouping.
        high = low = 0
        for draws in product(range(4), repeat=6):
            high += sum(x < 3 for x in draws) >= 3
            low += draws.count(0) >= 3
        self.assertEqual(d["numerators"]["exact_selection"], high*(4096-low)*4096)
        self.assertEqual(d["donors_in_pair"], {0: (4096-high)**2,
                         1: 2*high*(4096-high), 2: high**2})
        self.assertEqual(sum(d["paid_trials_after_silent_cut"].values()), 4**18)
        self.assertEqual(json.loads(json.dumps(d)),
                         json.loads(Path(__file__).with_name("severance.json").read_text()))

    def test_route_swap_and_replay(self):
        for i in s.ROUTES:
            h = [(int(r == i),)*6 for r in s.ROUTES]
            for mode in ("match", "action"):
                a, b = [s.train(h, mode, flag) for flag in (False, True)]
                self.assertEqual(a.data, b.data)
                self.assertEqual([r for r in s.ROUTES if a.send(r, 0) is not None], [i])

    def test_pair_balances_and_credit(self):
        a = s.train(((1,)*6,), "match")
        b = s.train(((1,)*6,), "action")
        self.assertEqual(s.pair(a, b), ((1, 0), (-1, 1)))
        self.assertEqual(s.pair(a, a2 := s.train(((1,)*6,), "match")), ((1, 1), (1, 1)))
        self.assertEqual(a2.send(0, 1, gate=0), None)
