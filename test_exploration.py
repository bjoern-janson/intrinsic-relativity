import json
from fractions import Fraction
from itertools import product
from pathlib import Path
import unittest

import exploration as e


class ExplorationTests(unittest.TestCase):
    def test_schedules(self):
        for w in e.WORLDS:
            self.assertEqual(e.policy(w, "separate"), e.policy(w, "controller"))
            t, h, _, s = w
            for r, fee in product(range(1, 7), (0, 1, 3)):
                # Construct visible evidence by visiting each cell of the prefix.
                observations = [(2, t) if lane == t and i == s else
                                (1, h) if lane == h and i == 1 else (0, lane)
                                for i in range(1, r+1) for lane in range(3)]
                leader = max(observations)[1]
                for mode in ("protected", "commit", "ignore"):
                    path = e.policy(w, mode, r, fee)
                    self.assertEqual(len(path), 24-fee)
                    left = 24-fee-3*r
                    pool = dict(commit=left, protected=(left+1)//2, ignore=0)[mode]
                    for lane in range(3):
                        self.assertEqual(path.count(lane), r + (left-pool+2-lane)//3
                                         + pool*(lane == leader))

    def test_formula_and_crossovers(self):
        for fee in (0, 1, 3):
            for r in range(1, 7):
                row = e.score("commit", r, fee)
                d = min(15, 24-fee-2*r-6)
                self.assertEqual(row["correct"], 18*d)
                self.assertEqual(row["wrong"], 6*(r-1)*d)
                self.assertEqual(row["wrong_absent"], 0)
        rows = [e.score("commit", r, 1) for r in range(1, 7)]
        for i, p in enumerate((Fraction(13,25), Fraction(3,7),
                               Fraction(5,17), Fraction(1,13))):
            scores = [2*p*x["correct"]+(1-p)*x["wrong"] for x in rows]
            self.assertEqual([j for j,v in enumerate(scores) if v==max(scores)], [i,i+1])

    def test_artifact(self):
        self.assertEqual(e.census(), json.loads(Path(__file__).with_name(
            "exploration.json").read_text()))

    def test_follow_up(self):
        for r in range(1, 7):
            for w in e.WORLDS:
                t,h,_,s = w
                stop = min(s or r, r)
                for fee in (0, 1):
                    path = e.policy(w, "monitor", r, fee)
                    self.assertEqual(len(path), 24-stop*fee)
                    self.assertEqual(path[:stop*3], tuple(range(3))*stop)
                    lane = t if s and s <= r else h
                    self.assertEqual(path.count(lane), 24-(2+fee)*stop)
