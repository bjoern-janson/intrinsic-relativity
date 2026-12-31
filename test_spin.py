from pathlib import Path
import importlib.util
import json
import unittest


@unittest.skipUnless(importlib.util.find_spec("numpy"), "Study 18 needs NumPy")
class SpinTests(unittest.TestCase):
    def test_geometry(self):
        from spin import boost, norm, unit, np
        rng = np.random.default_rng(42)
        for d in (3, 8, 64, 384):
            x = unit(rng.normal(size=(1024,d)))
            p = rng.normal(size=x.shape)
            p = unit(p)*rng.uniform(0,.4,(len(x),1))
            y = boost(x,p)
            np.testing.assert_allclose(norm(y), 1, atol=3e-15, rtol=0)
            np.testing.assert_allclose(boost(y,-p), x, atol=4e-15, rtol=0)
        q = np.array([[0.,0.,.05]])/1.000625
        np.testing.assert_allclose(boost(np.array([[1.,0.,0.]]), q),
                                   [[.995019,0.,.099689]], atol=5e-7)

    def test_independent_ridge(self):
        from spin import np, unit, data, evaluate, features
        for seed in range(3):
            c, y = data(seed)
            x = unit(features(c, seed))
            self.assertTrue(np.allclose(x[:2], unit(features(c[:2], seed))))
            hits = evaluate(x,y)
            for i, n in enumerate((16,64,128),1):
                design = np.vstack((x[:n], .1*np.eye(64)))
                target = np.vstack((np.eye(4)[y[:n]], np.zeros((64,4))))
                w = np.linalg.lstsq(design, target, rcond=None)[0]
                self.assertEqual(hits[i], ((x[128:256] @ w).argmax(1)==y[128:256]).sum())
            self.assertEqual(hits[0],32)

    def test_artifacts(self):
        from spin import report
        from spin_check import sweep
        from spin_delay import delays
        for name, run in (("spin", report), ("spin_check", sweep), ("spin_delay", delays)):
            expected = json.loads(Path(__file__).with_name(name+".json").read_text())
            self.assertEqual(json.loads(json.dumps(run())), expected)
