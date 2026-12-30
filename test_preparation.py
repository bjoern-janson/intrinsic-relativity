import importlib.util
import json
from pathlib import Path
import unittest


@unittest.skipUnless(importlib.util.find_spec("numpy"), "Study 11 needs NumPy")
class PreparationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        from preparation import run
        cls.r = run

    def test_graph_and_examples(self):
        r = self.r
        for seed in range(16):
            edges, order = r.world(seed)
            for a in range(2):
                self.assertEqual(sorted(row[a] for row in edges), list(range(16)))
            edges_seen, demos = r.dataset(edges, order, 3)
            self.assertEqual(len(edges_seen), 144)
            for i, (s, g, j) in enumerate(demos):
                x = s
                for a in r.WORDS[j]:
                    x = edges[x][a]
                self.assertEqual(x, g)
                for x0, g0, k in demos:
                    if k == j:
                        self.assertEqual(s == x0, g == g0)

    def test_independent_search(self):
        r = self.r
        edges, _ = r.world(17)
        step = lambda s, a: edges[s][a]
        generated = {(s, g): j for s, g, j in r.imagined(step)}
        for s in range(r.N):
            best = {}
            for j, (a, b, c) in enumerate(r.WORDS):
                goal = edges[edges[edges[s][a]][b]][c]
                best.setdefault(goal, j)
            for g in range(r.N):
                self.assertEqual(generated.get((s, g)), best.get(g))
                self.assertEqual(r.choose(step, s, g), r.WORDS[best.get(g, 0)])

    def test_work_and_abstention(self):
        r = self.r
        calls = []
        def counted(x, a):
            calls.append((x, a))
            return x + a
        self.assertEqual(r.choose(counted, 0, 3), (1, 1, 1))
        self.assertEqual(len(calls), 14)
        calls.clear()
        list(r.imagined(counted))
        self.assertEqual(len(calls), 14*r.N)
        self.assertEqual(r.choose(lambda x, a: None, 1, 3), (0, 0, 0))

    def test_certificate(self):
        r = self.r
        expected = json.loads(Path(r.__file__).with_name("results.json").read_text())
        results = r.report()
        for row in results.values():
            self.assertEqual(row["all"], row["held_out"] + row["seen_at_max"])
            self.assertEqual(row["all_valid_words"], 16*16*8)
            self.assertEqual(row["feedback"]-row["blind"], row["rescued"]-row["spoiled"])
            self.assertLessEqual(row["feedback"], row["reachable_after_slip"])
            for p in ("table", "direct", "filtered", "planner", "student", "guarded"):
                self.assertEqual(row["all_"+p], row["held_out_"+p]+row["seen_at_max_"+p])
        self.assertEqual(results, expected)
