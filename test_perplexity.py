from fractions import Fraction as F
from itertools import product, combinations
from pathlib import Path
from collections import defaultdict
import unittest
import json
import lamps
import same_target as st


class Study(unittest.TestCase):
    def test_artifact(self):
        actual = json.loads(json.dumps(lamps.report()))
        self.assertEqual(actual, json.loads(Path(__file__).with_name('perplexity.json').read_text()))
        self.assertEqual([sum(row['designs'] for row in a) for a in actual['census'].values()], [15,455,20475])
        self.assertEqual(actual['target_45'], {'matching':1,'chain':.5})
        self.assertEqual([d['guaranteed'] for d in actual['same_degrees']], [11,9])
        self.assertEqual([d['win'] for d in actual['reuse_surcharge'].values()], [.6,.6])

    def test_oracle(self):
        # Direct world tuples and two competing actions. No component or mask code.
        for n in (4,6):
            pairs = list(combinations(range(n),2))
            for probes in combinations(pairs,n//2):
                groups = defaultdict(list)
                for w in product((0,1), repeat=n):
                    groups[tuple(w[i] == w[j] for i,j in probes)].append(w)
                wins = sum(max(sum((w[i]+a)%2 == w[j] for w in group)
                               for a in (0,1)) for group in groups.values() for i,j in pairs)
                result = lamps.measure(n,probes)
                self.assertEqual(len(groups),result['transcripts'])
                self.assertAlmostEqual(wins/(len(pairs)*2**n),result['win'])

    def test_unseen_size(self):
        for k in (2,3,4,5):
            c, m = [lamps.measure(2*k,p) for p in lamps.designs(k).values()]
            for d in (c,m):
                self.assertEqual((d['probe_ppl'], d['lamp_ppl'],d['joint_bits']),(2,2,k))
            self.assertEqual(c['extra'],k*(k-1)//2)
            self.assertEqual(m['extra'],0)
            self.assertLess(c['pair_ppl'],m['pair_ppl'])

    def test_equal_perplexity_same_target(self):
        a,b = map(st.evaluate,st.FLIPS.values())
        self.assertEqual(a[0], b[0])
        self.assertEqual(a[0], F(1,2**144))
        self.assertEqual(a[1:],(F(5,7),0))
        self.assertEqual(b[1:],(F(4,7),F(1,7)))
        self.assertAlmostEqual(st.sharp_gap()[1],.1609640474436812)

    def test_penalty_curve(self):
        for i in range(101):
            c = F(i, 10)
            a, b = [st.evaluate(t, c)[2] for t in st.FLIPS.values()]
            self.assertEqual(a, (max(F(0),3-c)+max(F(0),2-c))/7)
            self.assertEqual(b, (1+3*max(F(0),1-c))/7)

    def test_mode_relabeling(self):
        for flips in st.FLIPS.values():
            self.assertEqual(st.evaluate(flips), st.evaluate(flips[::-1]))
            self.assertEqual(st.evaluate(flips), st.evaluate([12-v for v in flips]))


if __name__ == '__main__':
    unittest.main()
