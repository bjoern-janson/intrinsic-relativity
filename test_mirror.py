import unittest
from itertools import product

from mirror import advance, boundary, horizons, trial, twins


class MirrorTests(unittest.TestCase):
    def test_all_worlds(self):
        for mask, start, swap in product(range(8), range(16), (False, True)):
            edges, names = trial(mask, start, swap, 37 * mask + start)
            # Independent oracle: XOR span of cyclic shifts, using strings.
            bits = format(mask, "03b")
            span = {0}
            for i in range(3):
                delta = int(bits[i:] + bits[:i], 2)
                span |= {x ^ delta for x in span}
            reachable = set()
            expected = set()
            x = start
            for _ in range(6):
                reachable.update(x ^ d for d in span)
                expected.add(frozenset(names[x ^ d] for d in span))
                x = advance(x, 0, 0)
            self.assertEqual(set(edges), {names[x] for x in reachable})
            for x in reachable:
                for a in range(2):
                    self.assertEqual(edges[names[x]][a], names[advance(x, mask, a ^ swap)])
            self.assertEqual(boundary(edges), expected)
            seq, cycle = horizons(edges, names[start])
            self.assertEqual(len(seq[cycle]), (1, 8, 4, 2)[mask.bit_count()])

    def test_non_partition_endpoint_sets(self):
        # Overlapping choices merge even when no individual set spans all three.
        edges = {0: {0: 0, 1: 1}, 1: {0: 1, 1: 1}, 2: {0: 1, 1: 2}}
        self.assertEqual(boundary(edges), {frozenset(edges)})

    def test_twins(self):
        for a, b, u in product(range(8), range(8), range(2)):
            same = twins((a, b), u, True) == twins((a, b), u, False)
            self.assertEqual(same, a == b)
            if a == b:
                left, right = twins((a, b), u, True)
                self.assertEqual(left, right)

    def test_replay(self):
        live, names = trial(1)
        replay, other = trial(0)
        self.assertEqual(names, other)
        x = names[1]
        for _ in range(6):
            self.assertEqual(live[x][0], replay[x][0])
            self.assertNotEqual(live[x][1], replay[x][1])
            x = live[x][0]
