import unittest
from itertools import product

from eye import census, probe, sensitive


class SensitivityTests(unittest.TestCase):
    def test_one_possible_response(self):
        self.assertFalse(sensitive(probe(lambda x: 0)))

    def test_every_binary_rule_once(self):
        self.assertCountEqual(list(census()), [
            ((0, 0), False), ((0, 1), True),
            ((1, 0), True), ((1, 1), False),
        ])

    def test_relabeling_either_side_preserves_result(self):
        for (a, b), result in census():
            self.assertEqual(sensitive((b, a)), result)
            self.assertEqual(sensitive((1 - a, 1 - b)), result)

    def test_exact_readout_exists_iff_sensitive(self):
        for pair, result in census():
            decoders = product((0, 1), repeat=2)
            possible = any((d[pair[0]], d[pair[1]]) == (0, 1) for d in decoders)
            self.assertEqual(possible, result)


if __name__ == "__main__":
    unittest.main()
