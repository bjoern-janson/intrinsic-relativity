"""Cross-check Study 04 using cuts instead of the reachability search."""
from collections import Counter
from itertools import permutations, product
import unittest

from boundary import (components, make_rule, nested_rules, pair_census,
                      probe, responses, step_power, stride_census, triple_census)


def by_cuts(rule, state, h):
    # Strong connectivity iff every nonempty proper cut has an outgoing edge.
    def evolve(x):
        for _ in range(h):
            x = rule[x]
        return x
    base = evolve(state)
    changes = {a: base ^ evolve(state ^ a) for a in (1, 2, 4)}
    result = set()
    for part in (3, 5, 6, 7):
        cuts = [c for c in range(1, part) if c & part == c]
        if all(any(changes[a] & (part ^ c) for a in changes if a & c)
               for c in cuts):
            result.add(part)
    return result


class Boundaries(unittest.TestCase):
    def test_write_and_read(self):
        names = ('alias', 'independent', 'clock', 'swap', 'nand')
        signatures = [[probe(k, w) for k in names] for w in range(4)]
        self.assertEqual(set(signatures[0]), {(0, 3)})
        self.assertEqual(len(set(signatures[1])), 4)
        self.assertEqual(len(set(zip(*signatures))), 5)
        self.assertEqual(signatures[1][2], signatures[1][4])
        self.assertNotEqual(signatures[3][2], signatures[3][4])

    def test_two_bits(self):
        self.assertEqual(pair_census(), {(True, True): 4, (True, False): 5,
                                         (False, False): 7})
        self.assertEqual(step_power((3, 1, 2, 0), 2), tuple(range(4)))

    def test_direct_census(self):
        matches = set()
        for middle in product(range(8), repeat=6):
            f = (7,) + middle + (7,)
            if by_cuts(f, 0, 1) != {7}:
                continue
            end = by_cuts(f, 7, 1)
            if 7 in end and len(end) == 2:
                matches.add(f)
        self.assertEqual(len(matches), 768)
        self.assertEqual(matches, set(nested_rules()))
        self.assertEqual(triple_census(), {-1: 368, 0: 16, 1: 48, 2: 72, 3: 8})
        for h in range(1, 5):
            counts = Counter()
            for f in matches:
                pair, = by_cuts(f, 7, 1) - {7}
                detected = by_cuts(f, 7, h)
                counts[pair in detected, 7 in detected] += 1
            self.assertEqual(counts, stride_census(h))

    def test_all_permutations(self):
        for perm in permutations((1, 2, 4)):
            def rename(x):
                return sum(bit for i, bit in enumerate(perm) if x & (1 << i))
            rows = make_rule((2, 4, 1), (2, 5, 1))
            rule = [0]*8
            for x, y in enumerate(rows):
                rule[rename(x)] = rename(y)
            self.assertEqual(components(responses(rule, 0)), (7,))
            for h, expected in enumerate(({3, 7}, {6}, {5}, set()), 1):
                effect = responses(step_power(rule, h), 7)
                self.assertEqual(set(components(effect)), {rename(x) for x in expected})

    def test_clamp_and_release(self):
        f = make_rule((2, 4, 1), (2, 5, 1))
        self.assertEqual(f[6] | 4, 5)
        self.assertEqual(f[5] | 4, 6)
        self.assertNotEqual(f[7] & 3, f[3] & 3)
        self.assertEqual(tuple(step_power(f, 4)[x] for x in (7, 6, 5, 3)),
                         (7, 6, 5, 3))
