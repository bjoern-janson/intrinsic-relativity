import json
from pathlib import Path
import unittest

import moral as m


class MoralTests(unittest.TestCase):
    def test_external_oracle(self):
        # Represent cue sets by names and use intersection instead of masks.
        def names(x):
            return {name for name, flag in zip(m.CUES, reversed(f"{x:08b}"))
                    if flag == "1"}

        self.assertEqual(len(set(m.EXTERNAL)), 512)
        for model in m.MODELS:
            for x, ok in m.EXTERNAL:
                if isinstance(model, int):
                    expected = ok and bool(names(x) & names(model))
                elif model == "boundary":
                    expected = ok and "history" in names(x)
                elif model == "gesture":
                    expected = True
                else:
                    expected = ok
                self.assertEqual(m.transfer(model, x, ok), expected)

    def test_designs(self):
        self.assertEqual(len(m.FIXED), 10)
        self.assertEqual(len({m.trace(a, m.FIXED) for a in m.MODELS}), 258)
        for model in m.MODELS:
            calls = []

            def ask(x, ok):
                calls.append((x, ok))
                return m.transfer(model, x, ok)

            answer = m.adaptive(ask)
            self.assertLessEqual(len(calls), 9)
            self.assertEqual(m.trace(answer, m.EXTERNAL), m.trace(model, m.EXTERNAL))
        self.assertEqual(m.report()["forced_difference_set_sizes"], [1]*9 + [256])

    def test_mediation(self):
        self.assertEqual(m.compatible([((32, True), True), ((223, True), False)]),
                         [32, "boundary"])
        for x in range(256):
            for flag in (False, True):
                self.assertEqual(m.transfer("boundary", x, True, clamp=flag), flag)
                self.assertEqual(m.transfer(32, x, True, clamp=flag), bool(x & 32))

    def test_artifact(self):
        data = json.loads(Path(__file__).with_name("moral.json").read_text())
        self.assertEqual(data, json.loads(json.dumps(m.report())))
        self.assertEqual(data["conjunctions_decoded_as_never"], 28)
        self.assertEqual(data["class_sizes"], {"1": 257, "2": 1})

    def test_outside_family(self):
        for i in range(8):
            for j in range(i):
                def both(x, effective):
                    return effective and bool(x >> i & 1) and bool(x >> j & 1)

                self.assertEqual(m.adaptive(both), 0)
                self.assertFalse(any(both(*q) for q in m.FIXED))
                self.assertTrue(both(255, True))
