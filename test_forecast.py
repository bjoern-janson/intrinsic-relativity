from itertools import combinations
from pathlib import Path
import json
import unittest

import forecast as f


class ForecastTests(unittest.TestCase):
    def test_oracle(self):
        # Independently partition the codes by retained coordinate tuples.
        for codes in combinations(range(16), 4):
            rows = f.practice(codes)
            fits = f.fit(rows)
            for size in (2, 3, 4):
                valid = {sum(2**i for i in subset)
                         for subset in combinations(range(4), size)
                         if len({tuple((x >> i) % 2 for i in subset)
                                 for x in codes}) == 4}
                if valid:
                    break
            self.assertEqual(set(fits), valid)
            for mask, table in fits.items():
                for x in set(range(16)) - set(codes):
                    matches = [i for i, c in enumerate(codes) if not ((c ^ x) & mask)]
                    expected = matches[0] if matches else None
                    self.assertEqual(f.decide(mask, table, x, 1), expected)
                    self.assertIsNone(f.decide(mask, table, x, 2))

    def test_ambiguity(self):
        fits = f.fit(f.practice([0, 1, 2, 12]))
        self.assertEqual({m: f.decide(m, t, 4, 1) for m, t in fits.items()},
                         {7: 3, 11: 0})
        for m, table in fits.items():
            self.assertEqual([table[4 & m, 0, a] for a in range(4)], [-1]*4)
            self.assertIsNone(f.decide(m, table, 4, 1, penalty=3))

    def test_census(self):
        data = f.report()
        self.assertEqual(json.loads(json.dumps(data)),
                         json.loads(Path(__file__).with_name("forecast.json").read_text()))
        c = data["total"]
        self.assertEqual(c["probes"], 16*4*364)
        self.assertEqual(c["probes"], sum(n*k for k, n in data["source_multiplicity"].items()))
        self.assertEqual(c["paid_without_exact_loss"], 0)
        self.assertEqual(c["paid"], 32384)
        self.assertEqual(c["helped"], 18944)
        self.assertEqual(c["disagreement"], 9280)

    def test_unique_source_failure(self):
        codes = (0, 1, 2, 15)
        self.assertEqual([x for x in codes if (x ^ 14).bit_count() == 1], [15])
        fits = f.fit(f.practice(codes))
        self.assertEqual(list(fits), [3])
        self.assertEqual(f.decide(3, fits[3], 14, 1), 2)
        self.assertEqual(f.report()["unique_source"],
                         dict(right=4800, wrong=576, disagree=3456, skip=1728))
