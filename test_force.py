import json
from pathlib import Path
import unittest
from collections import Counter
import force as f


class ForceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(Path(__file__).with_name('force.json').read_text())

    def test_exact_costs(self):
        for r in f.RULES:
            for x in f.X:
                self.assertEqual(f.DEC[r][f.local(r,x)],x)
        d = self.data
        self.assertEqual(d['known']['255'], [2048*n for n in f.BALL])
        self.assertEqual(d['hidden']['1'],[2048]*9)
        self.assertEqual(d['probe']['success'][1:],d['known']['255'][:-1])
        self.assertEqual(len({t[1]&134 for t in f.DEC.values()}),8)

    def test_action_oracle(self):
        # Directly enumerate each legal flip set, rather than grouping by distance.
        for mask in f.MASKS:
            cells = list(f.groups(mask,False))
            for cell in (cells[:2]+cells[-1:]):
                got = f.score([cell])
                for budget in (0,2,5,8):
                    actions = [a for a in f.X if a.bit_count()<=budget]
                    want = sum(max(cell[g^a] for a in actions) for g in f.X)
                    self.assertEqual(got[budget],want)

    def test_construction(self):
        for mask in range(1,256,2):
            buckets = {}
            for y,x in enumerate(f.DEC[150]):
                buckets.setdefault(y&mask,Counter())[x&1] += 1
            single = sum(max(v.values()) for v in buckets.values())
            self.assertEqual(single,256 if mask&109==109 else 128)
        for k in range(9):
            count = 0
            for needed in f.X:
                left = k
                for i in range(8):
                    if needed & (1<<i):
                        if not left:
                            continue
                        left -= 1
                    count += 1
            self.assertEqual(f.built(109,k+4),count)

    def test_record(self):
        d = self.data
        for b,(hits,mask) in enumerate(d['priced']):
            self.assertGreaterEqual(hits,d['hidden']['255'][b])
            self.assertLessEqual(hits,d['known']['255'][b])
            self.assertLessEqual(mask.bit_count(),b)
        self.assertEqual(json.loads(json.dumps(f.report())),d)
