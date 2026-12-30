import unittest
from itertools import product

from genesis import census, classify, rules


def enumerate_paths(rule):
    """Independent oracle. Shortest paths within n states take at most n-1 steps."""
    n = len(rule)
    first_seen = False
    for inputs in product((0, 1), repeat=2 * (n - 1)):
        s = 0
        active = False
        for t in range(len(inputs) + 1):
            a, b = rule[s]
            if a != b:
                if t == 0:
                    return "already"
                active = first_seen = True
            elif active:
                return "can lose"
            if t < len(inputs):
                s = rule[s][inputs[t]]
    return "sustained" if first_seen else "never"


class GenesisTests(unittest.TestCase):
    def test_graph_search_matches_explicit_paths(self):
        for size in range(1, 4):
            for rule in rules(size):
                self.assertEqual(classify(rule), enumerate_paths(rule), rule)

    def test_counts(self):
        for n in range(1, 4):
            counts = census(n)
            self.assertEqual(sum(counts.values()), n ** (2*n))
            self.assertEqual(counts["already"], (n*n - n) * n ** (2*n-2))
        self.assertEqual(census(1), {"never": 1})
        self.assertEqual(census(2), {"already": 8, "never": 6, "can lose": 2})
        self.assertEqual(census(3), {"already": 486, "never": 123,
                                    "can lose": 112, "sustained": 8})

    def test_two_state_onsets(self):
        self.assertCountEqual([r for r in rules(2) if classify(r) == "can lose"],
                              [((1, 1), (0, 1)), ((1, 1), (1, 0))])

    def test_readout_without_prior_state(self):
        sustained = [r for r in rules(3) if classify(r) == "sustained"]
        def decodable(r):
            return any(all(d[r[s][x]] == x for s in (1, 2) for x in (0, 1))
                       for d in product((0, 1), repeat=3))
        self.assertEqual(sum(map(decodable, sustained)), 4)

    def test_sustained_does_not_require_a_shared_decoder(self):
        copy = ((1, 1), (1, 2), (1, 2))
        flip = ((1, 1), (1, 2), (2, 1))
        self.assertEqual(classify(copy), "sustained")
        self.assertEqual(classify(flip), "sustained")
        # In the second machine different inputs can produce the same state.
        self.assertEqual(flip[1][0], flip[2][1])
