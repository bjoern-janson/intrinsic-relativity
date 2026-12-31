from pathlib import Path
import json
import importlib.util
import unittest


@unittest.skipUnless(importlib.util.find_spec("numpy"), "Study 20 needs NumPy")
class PlanetTests(unittest.TestCase):
    def test_sun(self):
        from planet import sites, lit, np, TILTS
        x,y,z = sites().T
        np.testing.assert_allclose(x*x+y*y+z*z, 1)
        for t in range(65):
            phase = np.pi*t/32
            xr = x*np.cos(phase)-y*np.sin(phase)
            for tilt in TILTS:
                a = np.deg2rad(tilt)
                truth = xr*np.cos(a)+z*np.sin(a)>0
                self.assertEqual(sum(truth), 32)
                np.testing.assert_array_equal(lit(t,tilt), truth)
                np.testing.assert_array_equal(lit(t,90), z>0)
                np.testing.assert_array_equal(lit(t,0), ~lit(t+32,0))

    def test_replay(self):
        from planet import report
        saved = json.loads(Path("planet.json").read_text())
        self.assertEqual(json.loads(json.dumps(report())), saved)
        for angle in saved["overlap"]:
            for row in saved["hits"][angle]:
                self.assertEqual(row[0], row[-1])
