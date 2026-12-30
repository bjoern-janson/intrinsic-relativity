from itertools import permutations, product
import json
from pathlib import Path
import unittest

import distance as d


def success_sets(menu):
    """Independent bit-mask oracle. Combine all possible subtree outcomes."""
    masks = [sum(1 << x for x in q) for q in menu]
    wins = {1, 2, 4, 8}
    for _ in range(4):
        yield wins
        wins = wins | {(a & m) | (b & (15 ^ m))
                       for a, b, m in product(wins, wins, masks)}


class DistanceTests(unittest.TestCase):
    def test_policies(self):
        for menu in (d.EXACT, d.FINGERS):
            for depth, wins in enumerate(success_sets(menu)):
                for s in d.subsets(d.ALL):
                    want = sum(1 << x for x in s)
                    self.assertEqual(d.safe(s, menu, depth),
                                     any(w & want == want for w in wins))
                    if not s:
                        continue
                    score, tree = d.plan(s, menu, depth)
                    self.assertEqual(score, max(sum(d.WEIGHTS[x] for x in s if w >> x & 1)
                                                for w in wins))
                    outcomes = [d.timed(tree, menu, x, 2, 4) for x in sorted(s)]
                    self.assertTrue(all(len(trace) <= depth for _, trace in outcomes))
                    self.assertEqual(score, sum(d.WEIGHTS[x] for x, (y, _) in
                                                zip(sorted(s), outcomes) if x == y))

    def test_hidden_direction_and_names(self):
        r = d.roundtrips(d.DELAY)
        self.assertNotEqual(d.DELAY, tuple(zip(*d.DELAY)))
        self.assertEqual(r, d.roundtrips(tuple(zip(*d.DELAY))))
        for p in permutations(range(3)):
            matrix = tuple(tuple(d.DELAY[i][j] for j in p) for i in p)
            self.assertEqual(d.roundtrips(matrix), tuple(tuple(r[i][j] for j in p) for i in p))
        for i, j in permutations(range(3), 2):
            a, b = d.DELAY[i][j], d.DELAY[j][i]
            for menu in (d.EXACT, d.FINGERS):
                tree = d.plan(d.ALL, menu, 3)[1]
                for x in d.ALL:
                    y, trace = d.timed(tree, menu, x, a, b)
                    self.assertEqual((y, trace), d.timed(tree, menu, x, b, a))
                    self.assertEqual(y, x)
                    self.assertEqual(trace[0][0], r[i][j])

    def test_order_and_control(self):
        near, far, control = (d.report()[k] for k in ("near", "far", "near_with_fingers"))
        self.assertEqual([p["serial"][-1]["tick"] for p in (near, far, control)], [18, 16, 12])
        self.assertEqual([p["batch_deadline"] for p in (near, far, control)], [8, 9, 7])
        self.assertEqual(near["serial"][2]["minimal_failures"], [[0, 1, 2, 3]])
        for p in (near, far, control):
            indices = p["batch_indices"]
            keys = {tuple(x in p["questions"][i] for i in indices): x for x in d.ALL}
            self.assertEqual(len(keys), 4)

    def test_certificate(self):
        data = json.loads(Path(__file__).with_name("distance.json").read_text())
        self.assertEqual(json.loads(json.dumps(d.report())), data)
