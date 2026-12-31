import json
from pathlib import Path
import unittest
import blind as b


class Blind(unittest.TestCase):
    def test_contacts(self):
        for x in b.X:
            self.assertEqual(b.contact(x,'direct'),(x,x,0))
            self.assertEqual(b.contact(x,'relay'),(x,x,0))
            self.assertEqual(b.contact(x,'move'),(0,x,0))
            self.assertEqual(b.contact(x,'none'),(x,0,0))

    def test_independent_ring(self):
        # String neighborhoods, opposite indexing from the integer implementation.
        for rule in b.X:
            lookup = f'{rule:08b}'[::-1]
            seen = set()
            for x in b.X:
                s = f'{x:08b}'[::-1]
                row = s[-1]+s+s[0]
                out = ''.join(lookup[int(row[k:k+3],2)] for k in range(8))
                self.assertEqual(int(out[::-1],2), b.local(rule,x))
                seen.add(out)
            self.assertEqual(len(seen)==256,rule in (15,51,85,105,150,170,204,240))

    def test_interventions_and_inverse(self):
        f = [b.local(150,x) for x in b.X]
        for x,y in enumerate(f):
            self.assertEqual(f[f[f[y]]],x)
            self.assertEqual((y & 109).bit_count()%2,x&1)
            for i in range(8):
                self.assertEqual((y^f[x^(1<<i)]).bit_count(),3)
                for j in range(8):
                    if x==0:
                        counts = [0]*4
                        for z in b.X:
                            counts[2*((z>>i)&1)+((f[z]>>j)&1)] += 1
                        self.assertEqual(counts,[64]*4)
        self.assertEqual(b.audit(f)['smallest_masks'],[109])

    def test_behavior_and_descendants(self):
        for x in b.X:
            self.assertEqual({y for y in b.X if b.edges(y)==b.edges(x)}, {x,x^255})
            self.assertEqual(b.normalized(b.normalized(x)),b.normalized(x))
        f = [b.local(60,x) for x in b.X]
        self.assertEqual([v[0] for v in b.lineage(f).values()],[128,64,32,16,8,4,2,1,1])

    def test_replay(self):
        self.assertEqual(json.loads(json.dumps(b.report())),
                         json.loads(Path(__file__).with_name('blind.json').read_text()))
