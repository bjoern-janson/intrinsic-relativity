"""Cross-check observer frames independently of the component search."""
import json
from itertools import permutations, product
from math import factorial
from pathlib import Path
import unittest

from frames import (anchor_readout, calibrate, display, groups, physical,
                    report, single_calibration)
from boundary import responses


def cycles(sigma):
    unseen = set(range(len(sigma)))
    blocks = []
    while unseen:
        x = min(unseen)
        block = 0
        while x in unseen:
            unseen.remove(x)
            block |= 1 << x
            x = sigma[x]
        blocks.append(block)
    return tuple(sorted(blocks))


class Frames(unittest.TestCase):
    def test_replay(self):
        data = report()
        self.assertEqual(data, json.loads(Path(__file__).with_name('frames.json').read_text()))
        self.assertEqual(data['control'], dict(qualifying_rules=6,
                         distinct_squares=6, periods=[10]))
        for row, bell in zip(data['census'], [5, 15, 52, 203, 877], strict=True):
            self.assertEqual(row['frames'], factorial(row['bits']))
            self.assertEqual(row['partitions'], bell)
            self.assertEqual(row['single_cycle'], factorial(row['bits']-1))

    def test_every_frame(self):
        for n in range(3, 8):
            full = (1 << n) - 1
            for sigma in permutations(range(n)):
                p = display(sigma)
                f = physical(p)
                self.assertEqual(sorted(p), list(range(full + 1)))
                self.assertTrue(all(p[1 << i] == 1 << i for i in range(n)))
                self.assertTrue(all(x.bit_count() == y.bit_count() for x, y in enumerate(p)))
                self.assertTrue(all(p[f[x]] == p[x] ^ full and f[f[x]] == x
                                    for x in range(full + 1)))
                self.assertEqual(responses(f, 0), tuple(1 << j for j in sigma))
                self.assertEqual(groups(responses(f, 0)), cycles(sigma))
                self.assertEqual(groups(responses(f, full)), cycles(sigma))

    def test_adaptive_obstruction(self):
        # Along any transcript from a single cycle, a transposition of two
        # uncovered channels gives the same answers and splits the cycle.
        for n in range(3, 8):
            sigma = tuple(range(1, n)) + (0,)
            p = display(sigma)
            full = (1 << n) - 1
            for j in range(n):
                for k in range(j):
                    alt = tuple(k if i == j else j if i == k else i for i in sigma)
                    self.assertEqual(len(cycles(alt)), 2)
                    other = display(alt)
                    for i in set(range(n)) - {j, k}:
                        self.assertEqual(p[full ^ (1 << i)], other[full ^ (1 << i)])
                    for a in range(full + 1):
                        if (a >> j) & 1 == (a >> k) & 1:
                            self.assertEqual(anchor_readout(p, a), anchor_readout(other, a))

    def test_exhaustive_three_bit_isometries(self):
        # Fix zero. All isometries must send each neighbor to a neighbor.
        for singles in permutations((1, 2, 4)):
            count = 0
            for rest in permutations((3, 5, 6, 7)):
                p = (0, singles[0], singles[1], rest[0], singles[2], *rest[1:])
                if all((p[x] ^ p[x ^ i]).bit_count() == 1
                       for x, i in product(range(8), (1, 2, 4))):
                    count += 1
                    self.assertTrue(all(p[x ^ (1 << i)] == p[x] ^ singles[i]
                                        for x, i in product(range(8), range(3))))
            self.assertEqual(count, 1)

    def test_example_and_invalid_channels(self):
        p = display((1, 2, 0))
        self.assertEqual(p, (0, 1, 2, 5, 4, 6, 3, 7))
        self.assertEqual(physical(p), (7, 5, 3, 2, 6, 1, 4, 0))
        with self.assertRaises(ValueError):
            display((1, 0))
        with self.assertRaises(ValueError):
            calibrate(3, lambda mask: (0, 0, 0))
        with self.assertRaises(ValueError):
            single_calibration(3, lambda j: 6)
