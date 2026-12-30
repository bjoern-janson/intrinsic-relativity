import json
from itertools import combinations, product
from pathlib import Path
import unittest

from theseus import swap
from waking import capacity, census, history, reader, report, reservoir, tick


class WakingTests(unittest.TestCase):
    def test_records_against_direct_paths(self):
        # Build every labelled transcript without using the orbit algorithm.
        # After N positive steps a finite N-state path can add no new record.
        states = range(4)
        for rule in product(states, repeat=4):
            for h in (1, 2, 3, 4, None):
                best = 0
                for size in range(1, 5):
                    for code in combinations(states, size):
                        rows = set()
                        for start in code:
                            x = start
                            for t in range((h or 4)+1):
                                rows.add((x, start, t > 0))
                                x = rule[x]
                        valid = len({r[0] for r in rows}) == len(rows)
                        got = reader(rule, code, h)
                        self.assertEqual(got is not None, valid)
                        if valid:
                            best = size
                            for x, start, ran in rows:
                                self.assertEqual(got[x], (start, ran))
                self.assertEqual(capacity(rule, h), best)

    def test_recurrence(self):
        counts = census()
        self.assertEqual(counts["4"], counts["unbounded"])
        self.assertEqual(counts["unbounded"]["reversible"], [24, 0, 0])
        self.assertEqual(counts["unbounded"]["irreversible"], [0, 220, 12])
        for n in range(1, 8):
            for h in range(1, n+1):
                k = n // (h+1)
                rule = list(range(n))
                for i in range(k):
                    start = i*(h+1)
                    rule[start:start+h+1] = [*range(start+1, start+h+1), start]
                self.assertEqual(capacity(rule, h), k)

    def test_replacement(self):
        for x, pulse in product(range(4), range(2)):
            self.assertEqual(divmod(tick(x, pulse), 2), swap(divmod(x, 2), pulse))
        for x in range(4):
            live = history(x, [1]*4, "live")
            fresh = history(x, [1]*4, "fresh")
            paused = history(x, [1]*4, "pause")
            self.assertEqual(len({s for s, _ in fresh}), 5)
            self.assertEqual(len({s for s, _ in live}), 1)
            self.assertEqual([v for _, v in live], [v for _, v in fresh])
            self.assertEqual(live[-1][1], paused[-1][1])
            self.assertEqual(fresh[-1][1], x)

    def test_reversible_environment(self):
        for h in range(1, 33):
            rule = reservoir(h)
            self.assertEqual(sorted(rule), list(range(4*h)))
            for msg in (0, 1):
                x = msg*h
                for _ in range(h):
                    x = rule[x]
                    self.assertEqual(x//h, msg+2)
                self.assertEqual(rule[x], msg*h)

    def test_certificate(self):
        expected = json.loads(Path(__file__).with_name("waking.json").read_text())
        self.assertEqual(json.loads(json.dumps(report())), expected)
        self.assertEqual(expected["replacement"]["histories"], 16384)
        self.assertEqual(expected["replacement"]["max_distinct_value_traces_per_start_and_input"], 1)
