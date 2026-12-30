from itertools import product
import unittest

from hosts import RULES, census_by_depth, loops, open_paths


class HostTests(unittest.TestCase):
    def test_direct_assignment_search(self):
        # Independent check: try all assignments without using propagation.
        for n in range(1, 7):
            for links in product(RULES, repeat=n):
                valid = [v for v in product((0, 1), repeat=n + 1)
                         if all(v[i] == rule[v[i+1]]
                                for i, rule in enumerate(links))]
                self.assertCountEqual(open_paths(links), valid)
                closed = [v[:-1] for v in valid if v[0] == v[-1]]
                self.assertCountEqual(loops(links), closed)

    def test_counts(self):
        for n in range(1, 7):
            self.assertEqual(census_by_depth(n), {
                (1, 1): 4**n - 2**n,
                (2, 2): 2**(n-1),
                (2, 0): 2**(n-1),
            })

    def test_every_open_record_has_a_longer_and_a_cyclic_completion(self):
        for n in range(7):
            for links in product(RULES, repeat=n):
                for record in open_paths(links):
                    longer = links + ((0, 1),)
                    self.assertIn(record + (record[-1],), open_paths(longer))
                    # Close with a sensitive rule, even for a one-level record.
                    closing = (0, 1) if record[-1] == record[0] else (1, 0)
                    self.assertIn(record, loops(links + (closing,)))

    def test_inversion_depends_on_closure(self):
        invert = (1, 0)
        self.assertEqual(loops((invert,)), ())
        self.assertCountEqual(loops((invert, invert)), [(0, 1), (1, 0)])
        with self.assertRaises(ValueError):
            loops(())
