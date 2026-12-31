import json
from itertools import product
from pathlib import Path
import unittest

import passage as p


class PassageTests(unittest.TestCase):
    def test_order(self):
        a, b = (2, 3, 0, 0), (0, 0, 0, 2)
        self.assertEqual(p.classify((a, b)), ("AB", "B"))
        self.assertEqual([b[a[i]] for i in (0, 1)], [0, 2])
        self.assertEqual([a[b[i]] for i in (0, 1)], [2, 2])

    def test_independent_partition_oracle(self):
        # Refine single states, then search forward for a merged class.
        for a, b in product(p.MAPS, repeat=2):
            colors = (0, 0, 1, 1)
            depth = None
            for n in (1, 2):
                colors = tuple((colors[i], colors[a[i]], colors[b[i]]) for i in range(4))
                if colors[0] != colors[1] and depth is None:
                    depth = n
            pairs = {(0, 1)}
            for distance in range(7):
                if any(colors[x] == colors[y] for x, y in pairs):
                    break
                pairs = {(r[x], r[y]) for r in (a, b) for x, y in pairs}
            else:
                distance = None
            words = p.classify((a, b))
            self.assertEqual(tuple(None if w is None else len(w) for w in words),
                             (depth, distance))

    def test_counts(self):
        data = p.census()
        self.assertEqual(json.loads(json.dumps(data)),
                         json.loads(Path(__file__).with_name("passage.json").read_text()))
        c = data["counts"]
        self.assertEqual(c["inaccessible"] + c["erasable"] + c["persistent"], 65536)
        self.assertEqual(c["different_final_visibility_by_order"], sum(
            ((a[b[0]] < 2) != (a[b[1]] < 2)) != ((b[a[0]] < 2) != (b[a[1]] < 2))
            for a, b in product(p.MAPS, repeat=2)))
