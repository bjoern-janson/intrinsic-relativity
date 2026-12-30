"""Reconstruct the partial decoder independently and check the study crosswalk."""
import json
from itertools import combinations, permutations, product
from pathlib import Path
import unittest

import boundary, distance, eye, frames, genesis, hosts, mirror, soup, theseus, waking
from identifiability import bounds, cells, common_classes, report

ROOT = Path(__file__).parent


def raw_target(f, baseline):
    edges = {(a, b) for a, b in permutations((1, 2, 4), 2)
             if not f[baseline ^ a] & b}
    # For three vertices each proper cut has a singleton side.
    if len({a for a, b in edges}) < 3 or len({b for a, b in edges}) < 3:
        return None
    return {a | b for a, b in edges if (b, a) in edges}


def raw_trials():
    for middle in product(range(8), repeat=6):
        f = (7, *middle, 7)
        if raw_target(f, 0) != set():
            continue
        targets = raw_target(f, 7)
        if not targets or len(targets) != 1:
            continue
        answers = []
        states = [f[6], f[5], f[3]]
        for _ in range(2, 67):
            states = [f[x] for x in states]
            answers.extend(states)
        yield targets.pop(), bytes(answers)


class Partial(unittest.TestCase):
    def test_domain_and_dependence(self):
        with self.assertRaises(ValueError):
            bounds([], "ABC")
        with self.assertRaises(ValueError):
            bounds(["D"], "ABC")
        b = bounds(["AB", "AC"], "ABC")
        self.assertEqual(b["necessary"], set("A"))
        self.assertEqual(b["possible"], set("ABC"))
        self.assertNotIn(frozenset("BC"), b["alternatives"])
        self.assertEqual(bounds([set()], "ABC")["excluded"], set("ABC"))

    def test_raw_certificate(self):
        saved = json.loads((ROOT / "identification.json").read_text())
        self.assertEqual(saved, report())
        rows = list(raw_trials())
        self.assertEqual(len(rows), 768)
        for n, field in [(1, "first_probe"), (2, "short_decoder")]:
            counts = {}
            for target, seq in rows:
                key = ",".join(format(x, "03b") for x in seq[:3*n:3])
                counts.setdefault(key, []).append(target)
            self.assertEqual(set(counts), set(saved[field]))
            for key, values in counts.items():
                cell = saved[field][key]
                self.assertEqual(cell["rules"], len(values))
                self.assertEqual(cell["pairs"], sorted({{3:"AB",5:"AC",6:"BC"}[v] for v in values}))
                for bit, name in zip((1, 2, 4), "ABC"):
                    self.assertEqual(name in cell["necessary"], all(v & bit for v in values))
                    self.assertEqual(name in cell["possible"], any(v & bit for v in values))
                    self.assertEqual(name in cell["excluded"], not any(v & bit for v in values))
                if n == 2:
                    self.assertTrue(cell["necessary"])

        # Independent direct tabulation. Abort a plan as soon as one
        # transcript admits AB, AC and BC (flags 1, 2, 4 respectively).
        flagged = [({3:1, 5:2, 6:4}[t], seq) for t, seq in rows]
        def score(i, j, abort):
            bucket = [0]*64
            for flag, seq in flagged:
                k = seq[i]*8 + seq[j]
                bucket[k] |= flag
                if abort and bucket[k] == 7:
                    return -1
            if abort:
                return sum(bucket[seq[i]*8 + seq[j]] in (1, 2, 4) for _, seq in flagged)
            return sum(bucket[seq[i]*8 + seq[j]] != 7 for _, seq in flagged)
        self.assertEqual(max(score(i, i, False) for i in range(195)), 256)
        scores = [score(i, j, True) for i, j in combinations(range(195), 2)]
        self.assertEqual(sum(v >= 0 for v in scores), 12)
        self.assertEqual(max(scores), 50)
        self.assertEqual(score(0, 183, True), 50)
        self.assertEqual(score(0, 3, True), 32)

    def test_independent_readers(self):
        rows = list(raw_trials())
        # Enumerate every binary question the tick-two reader could answer.
        # Keep it only if the other reader(s) can answer it independently.
        def shared(indices):
            possible = []
            for mask in range(256):
                flags = [bool(mask & (1 << seq[0])) for _, seq in rows]
                if all(len({(seq[i], b) for (_, seq), b in zip(rows, flags)}) ==
                       len({seq[i] for _, seq in rows}) for i in indices):
                    possible.append(mask)
            return possible
        self.assertEqual(shared([3]), [0, 126, 129, 255])
        self.assertEqual(shared([3, 6]), [0, 255])
        for pair, seq in rows:
            self.assertEqual(seq[0] in (0, 7), seq[3] == 7)
            if seq[3] == 7:
                self.assertTrue(pair & 1)
        profiles = [[seq[i] for _, seq in rows] for i in (0, 3, 6)]
        self.assertEqual(sorted(map(len, common_classes(*profiles[:2]))), [192, 576])
        self.assertEqual(len(common_classes(*profiles)), 1)

    def test_refinement(self):
        rows = list(raw_trials())
        prev = {b"": bounds(["AB", "AC", "BC"], "ABC")}
        for length in range(1, 6):
            curr = cells(rows, lambda r:r[1][:length],
                         lambda r:{3:"AB",5:"AC",6:"BC"}[r[0]], "ABC")
            for key, (_, child) in curr.items():
                parent = prev[key[:-1]]
                self.assertLessEqual(parent["necessary"], child["necessary"])
                self.assertLessEqual(child["possible"], parent["possible"])
                self.assertLessEqual(child["alternatives"], parent["alternatives"])
            prev = {k:b for k, (_, b) in curr.items()}

    def test_foundations(self):
        flags = ("property", "activity")
        options = [[name for name, flag in zip(flags, row) if flag] for row in soup.readings()]
        self.assertEqual(len(bounds(options, flags)["alternatives"]), 4)
        sensitive = [rule for rule, ok in eye.census() if ok]
        self.assertFalse(bounds(([rule.index(1)] for rule in sensitive), [0,1])["necessary"])
        self.assertEqual({x[0] for x in hosts.open_paths([(1,1)])}, {1})
        persistent = [f for f in genesis.rules(3) if genesis.classify(f) == "sustained"]
        self.assertEqual(sum(f[1] == f[2] for f in persistent), 4)

    def test_boundaries(self):
        graph = boundary.components(boundary.responses((7,5,3,6,6,2,5,7), 7))
        self.assertEqual(set(graph), {3, 7})
        def display_rule(code):
            f = frames.physical(code)
            return tuple(code[f[i]] for i in frames.inverse(code))
        result = cells([frames.display(p) for p in permutations(range(3))], display_rule,
                       lambda c: frames.groups(boundary.responses(frames.physical(c), 0)),
                       range(1, 8))
        self.assertEqual(len(result), 1)
        self.assertEqual(len(next(iter(result.values()))[1]["alternatives"]), 5)
        for x, u in product(range(8), range(2)):
            self.assertEqual(mirror.twins((x,x), u, False), mirror.twins((x,x), u, True))

    def test_histories_and_access(self):
        h = theseus.run("G", (0,1), (0,)*6)
        self.assertEqual(theseus.observe(h,"G",0,6), theseus.observe(h,"G",1,6))
        traces = cells(("live", "fresh"), lambda m:tuple(x for _, x in waking.history(0,[1]*4,m)),
                       lambda m:[m], ("live", "fresh"))
        self.assertFalse(next(iter(traces.values()))[1]["necessary"])
        self.assertEqual(distance.roundtrips(distance.DELAY),
                         distance.roundtrips(tuple(zip(*distance.DELAY))))
        # Study 11 is a protocol check, not an impossibility theorem.
        audit = json.loads((ROOT / "preparation/audit.json").read_text())
        paired = audit["3"]["rehearsal"]
        self.assertEqual((paired["paired"], paired["included"], paired["excluded"]),
                         (3612, 3601, 1))
