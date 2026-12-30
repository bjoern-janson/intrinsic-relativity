"""Independent checks for Study 05, including finite certificates."""
from collections import defaultdict
from itertools import combinations
import json
from pathlib import Path
import unittest

from boundary import responses, components, step_power
from delayed import dataset, invariant_counts, report, FIXED
from hidden import device, recover, system


def mutual_pairs(rule, n):
    full = (1 << n) - 1
    return {i | j for i, j in combinations([1 << k for k in range(n)], 2)
            if not rule[full ^ i] & j and not rule[full ^ j] & i}


class Delayed(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rules, cls.labels, cls.data = dataset()
        cls.plan = json.loads(Path(__file__).with_name('plan.json').read_text())

    def test_exact_replay(self):
        self.assertEqual(self.plan, report())
        self.assertEqual(len(set(self.rules)), 768)

    def test_all_delays(self):
        totals = [0, 0]
        for f, target in zip(self.rules, self.labels):
            g = tuple(range(8))
            persistent = {target, 7}
            for h in range(1, 68):
                g = tuple(f[x] for x in g)
                persistent &= set(components(responses(g, 7)))
                if h == 7:
                    seventh = g
            self.assertEqual(g, seventh)
            totals[0] += target in persistent
            totals[1] += 7 in persistent
        self.assertEqual(totals, [0, 12])
        self.assertEqual(invariant_counts(self.rules), totals)

    def test_plans_from_raw_dynamics(self):
        decoder = {}
        for f in self.rules:
            pair, = mutual_pairs(f, 3)
            def read(h, i):
                return step_power(f, h)[7 ^ (1 << i)]
            key = tuple(read(h, i) for h, i in FIXED)
            self.assertEqual(decoder.setdefault(key, pair), pair)
            node = self.plan["adaptive_plan"]
            depth = 0
            while isinstance(node, dict):
                bit, time = node["probe"].split("@")
                self.assertIn(int(time), (2, 3, 4))
                value = read(int(time), "ABC".index(bit))
                node = node["answers"][format(value, '03b')]
                depth += 1
            self.assertLessEqual(depth, 3)
            self.assertEqual(node, {3: "AB", 5: "AC", 6: "BC"}[pair])
        self.assertEqual(len(decoder), 284)

    def test_no_two_adaptive_probes(self):
        # For each first probe, find an answer class defeating every second probe.
        def fails(group, second):
            seen = {}
            for i in group:
                if seen.setdefault(second[i], self.labels[i]) != self.labels[i]:
                    return True
            return False
        for first in self.data.values():
            groups = defaultdict(list)
            for i, value in enumerate(first):
                groups[value].append(i)
            self.assertTrue(any(all(fails(g, q) for q in self.data.values())
                                for g in groups.values()))

    def test_no_four_fixed_probes(self):
        # Independently cover conflicts by unions of two-probe coverage masks.
        cert = self.plan["fixed_lower_bound_rule_pairs"]
        for a, b in cert:
            self.assertNotEqual(self.labels[a], self.labels[b])
        masks = {sum(1 << k for k, (a, b) in enumerate(cert) if v[a] != v[b])
                 for v in self.data.values()}
        two = {a | b for a in masks for b in masks}
        full = (1 << len(cert)) - 1
        self.assertFalse(any(a | b == full for a in two for b in two))

    def test_hidden_and_recovered(self):
        for n in range(4, 11):
            full = (1 << n) - 1
            for keep in (False, True):
                reference = system(n, (0, 1), keep_background=keep)
                square = step_power(reference, 2)
                if keep and n >= 5:
                    self.assertGreater(len(set(square)), 1)
                else:
                    self.assertEqual(set(square), {full})
                for a, b in combinations(range(n), 2):
                    f = system(n, (a, b), keep_background=keep)
                    self.assertEqual(f[0], full)
                    self.assertEqual(f[full], full)
                    self.assertEqual(step_power(f, 2), square)
                    self.assertEqual(step_power(f, 3), square)
                    self.assertEqual(responses(f, 0), responses(reference, 0))
                    self.assertEqual(mutual_pairs(f, n), {(1 << a) | (1 << b)})
                    for x in (0, full):
                        rows = responses(f, x)
                        for start in range(n):
                            seen = 1 << start
                            for _ in range(n):
                                for i in range(n):
                                    if seen & (1 << i):
                                        seen |= rows[i]
                            self.assertEqual(seen, full)
                        self.assertEqual(sum(r.bit_count() for r in rows), 2*n)
                    self.assertEqual(recover(n, device(f)), responses(f, full))

    def test_remove_precondition(self):
        # All three targets with the identical initial graph and identical F^2 = F^3.
        family = [(7,4,2,2,2,2,4,7), (7,4,2,4,2,4,2,7), (7,4,2,5,2,2,2,7)]
        self.assertEqual({components(responses(f, 0)) for f in family}, {(3, 7)})
        self.assertEqual({components(responses(f, 7)) for f in family},
                         {(3, 7), (5, 7), (6, 7)})
        self.assertEqual({step_power(f, h) for f in family for h in (2, 3)},
                         {(7, 2, 2, 2, 2, 2, 2, 7)})
