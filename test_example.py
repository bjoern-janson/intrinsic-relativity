"""Check the front-page example against Study 03 and its two readers."""
import unittest

from example import RULE, possible_inputs
from genesis import classify


class ReaderTests(unittest.TestCase):
    def test_sustained_after_initial_step(self):
        names = "ABC"
        rule = tuple(tuple(names.index(s) for s in RULE[k]) for k in names)
        self.assertEqual(classify(rule), "sustained")
        self.assertEqual(RULE["A"], ("B", "B"))

    def test_every_transition_after_onset(self):
        for before in "BC":
            for bit in (0, 1):
                after = RULE[before][bit]
                self.assertEqual(possible_inputs(after), {0, 1})
                self.assertEqual(possible_inputs(after, before), {bit})

    def test_scope_and_example(self):
        self.assertEqual(possible_inputs("B", "C"), {1})
        with self.assertRaises(ValueError):
            possible_inputs("B", "A")
