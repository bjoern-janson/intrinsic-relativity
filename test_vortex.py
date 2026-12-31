import importlib.util
import unittest
import json
from pathlib import Path


@unittest.skipUnless(importlib.util.find_spec("numpy"), "Study 19 needs NumPy")
class VortexTests(unittest.TestCase):
    def test_path(self):
        from vortex import routing, np
        dst = np.argsort(routing('vortex'))
        x = 0
        path = []
        for _ in range(64):
            path.append(x)
            x = dst[x]
        self.assertEqual(len(set(path)),64)
        self.assertEqual(x,0)
        self.assertEqual(path[:16], list(range(16)))
        for t in range(65):
            self.assertEqual(sum(path[(i+t)%64]<16 for i in range(16)),
                             max(0,16-min(t,64-t)))

    def test_isometry(self):
        from vortex import np, setup, travel, unit
        _,_,a = setup(96)
        x = unit(np.random.default_rng(42).normal(size=(3,64,4)))
        y = x.copy()
        for _ in range(64):
            y = travel(y,'vortex',a)
        def gram(z):
            f = z.reshape(3,-1)
            return f @ f.T
        np.testing.assert_allclose(gram(x),gram(y),atol=1e-12)
        self.assertFalse(np.allclose(x,y))

    def test_saved(self):
        import vortex as v
        from vortex_probe import probe
        d = json.loads(Path("vortex.json").read_text())
        rows = json.loads(Path("vortex_probe.json").read_text())
        for i,s in enumerate(d["seeds"]):
            self.assertEqual(rows[i],probe(s))
            self.assertEqual([rows[i][str(t)][2] for t in v.GAPS],
                             d["hits"]["rim"]["vortex"][i])
        for mode in v.MODES:
            for name in ('all','rim'):
                self.assertEqual(v.scores(96,mode,name=='rim'),d["hits"][name][mode][0])
