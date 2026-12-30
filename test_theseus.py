import json
from itertools import product
from pathlib import Path
import unittest

from theseus import (AND, OR, BITS, SCHEDULE, advance, assay, mergers,
                     observe, report, run)


def exchanged(state):
    rename = dict(zip("xywz", "wzxy"))
    return {rename.get(k, k): v for k, v in state.items()}


def equivariant(table):
    # Check every local transition, including off-trajectory disagreements.
    for t in range(1, 7):
        keys = sorted(set(SCHEDULE["G"][t-1].replace(" ", "")))
        for values in product(range(2), repeat=len(keys)):
            state = dict(zip(keys, values))
            for u in range(2):
                out = advance("G", t, state, None, u, table)
                other = advance("G", t, exchanged(state), None, u, table)
                if exchanged(out) != other:
                    return False
    return True


class TheseusTests(unittest.TestCase):
    def test_symmetry(self):
        tables = list(product(range(2), repeat=4))
        self.assertEqual(len(list(mergers())), 4)
        self.assertEqual([m for m in tables if equivariant(m) and m in mergers()],
                         [AND, OR])
        for m in mergers():
            scores = [assay("G", b, m)["feedback"] for b in (0, 1)]
            self.assertEqual(sorted(scores), [8, 8] if equivariant(m) else [0, 16])

    def test_all_inputs(self):
        # Independent endpoint oracle. Six swaps cancel and pulse parity
        # on alternating ticks controls the two final bits.
        for (a, b), u in product(BITS, product(range(2), repeat=6)):
            target = a ^ u[1] ^ u[3] ^ u[5], b ^ u[0] ^ u[2] ^ u[4]
            for w in SCHEDULE:
                expected = target
                if w == "D":
                    expected = target[0] ^ u[1], target[1] ^ u[2]
                for m in (mergers() if w == "G" else [AND]):
                    h = run(w, (a, b), u, m)
                    for branch in range(len(SCHEDULE[w][-1].split())):
                        self.assertEqual(observe(h, w, branch, 6), expected)
                    if w == "G":
                        self.assertEqual(h[2]["y"], h[2]["z"])

    def test_interventions(self):
        for name, row in report()["worlds"].items():
            w = name[0]
            self.assertEqual(row["original_sites"], 2 if name.endswith("/ab") else 0)
            self.assertEqual(row["overlap_all"], w in "ABG" or name == "E/ab")
            self.assertEqual(row["matches"], 16)
            self.assertEqual(row["min_states"], 4)
            self.assertEqual(row["early"], 0 if w == "F" else 32)
            self.assertEqual(row["late"], 0 if w == "F" else 32)
            self.assertEqual(row["joint"], 0 if w in "DF" else 16)
            self.assertEqual(row["feedback"], {"D": 0, "F": 0, "G": 8}.get(w, 16))
            self.assertEqual(row["final_matches_of_256"], 64 if w == "D" else 256)

    def test_separation(self):
        for initial in BITS:
            u = (0,) * 6
            ref = run("G", initial, u)
            for site in "xywz":
                changed = run("G", initial, u, flip=(4, site))
                for branch, pair in enumerate(("xy", "wz")):
                    self.assertEqual(observe(ref, "G", branch, 6) !=
                                     observe(changed, "G", branch, 6), site in pair)

    def test_certificate(self):
        expected = json.loads(Path(__file__).with_name("theseus.json").read_text())
        self.assertEqual(json.loads(json.dumps(report())), expected)
