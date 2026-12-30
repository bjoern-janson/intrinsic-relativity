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


@unittest.skipUnless(importlib.util.find_spec("numpy"), "Study 11 needs NumPy")
class RehearsalTests(unittest.TestCase):
    def test_split_is_disjoint_and_complete(self):
        from preparation import audit
        for n in (31, 32, 127, 128):
            rows = [(i//16, i%16, 0) for i in range(n)]
            a, b = audit.split(rows, 42)
            self.assertLessEqual(abs(len(a)-len(b)), 1)
            self.assertCountEqual(a+b, rows)
            self.assertTrue(set(a).isdisjoint(b))

    def test_conflicts_ignore_wrong_teacher_labels(self):
        from preparation import audit
        # Word 000 is identity, word 001 swaps the sites.
        edges = [[0, 1], [1, 0]]
        halves = [[(0, 0, 0)], [(0, 1, 1)]]
        policies = [lambda s, g: 0, lambda s, g: 1]
        score = audit.score(halves, policies, {(0, 0)}, edges)
        self.assertEqual(score["excluded_conflict"], 1)
        # A wrong teacher label that shares exactly one endpoint must
        # not count as evidence against a correct excluded prediction.
        score = audit.score([[(0, 0, 0)], [(0, 1, 0)]],
                            [lambda s, g: 0]*2, {(0, 0)}, edges)
        self.assertEqual(score["both"], 1)
        self.assertEqual(score["excluded_conflict"], 0)

    def test_full_extension(self):
        from preparation import audit
        saved = json.loads(Path(audit.__file__).with_name("audit.json").read_text())
        self.assertEqual(audit.report(), saved)
        for block in saved.values():
            t, p, worlds = (block[k] for k in ("replication", "rehearsal", "worlds"))
            self.assertEqual([w["seed"] for w in worlds], list(range(16, 80)))
            self.assertEqual(sum(w["n"] for w in worlds), t["held_out"])
            self.assertEqual(p["eligible"], t["held_out"])
            for name in ("planner", "student", "table"):
                self.assertEqual(sum(w[name] for w in worlds), t["held_out_"+name])
            for name in ("included", "excluded", "paired"):
                self.assertEqual(sum(w[name] for w in worlds), p[name])
            self.assertEqual(p["included"] + p["excluded"] - p["both"] + p["neither"],
                             p["paired"])
            self.assertLessEqual(p["excluded_conflict"]+p["excluded"], p["paired"])
