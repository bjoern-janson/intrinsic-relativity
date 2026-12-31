import importlib.util
import json
from pathlib import Path
import unittest
from unittest.mock import patch


@unittest.skipUnless(importlib.util.find_spec("numpy"), "Study 21 requires NumPy")
class AdaptTests(unittest.TestCase):
    def test_policies(self):
        import adapt as a
        records = json.loads(Path("adapt.json").read_text())
        self.assertEqual([r["seed"] for r in records],list(a.SEEDS))
        for r in records:
            cal, test = map(a.np.array,(r["calibration"], r["test"]))
            self.assertEqual(a.assess(cal,test),r["policies"])
            for name in ("global","context","delay","task","wrong_task",
                         *(f"lock{j}" for j in range(5))):
                pick = r["policies"][name]["choice"]
                self.assertEqual(pick,a.assess(cal,128-test)[name]["choice"])
                if name.startswith("lock"):
                    self.assertEqual(len({a.GRID[i][int(name[-1])] for row in pick for i in row}),1)
                for k,row in enumerate(pick):
                    for j,i in enumerate(row):
                        self.assertEqual(r["policies"][name]["hits"][k][j],test[i,k,j])
                        if name=="context":
                            self.assertEqual(cal[i,k,j],max(cal[:,k,j]))
                        if name=="global":
                            self.assertEqual(cal[i].sum(),max(x.sum() for x in cal))

    def test_labels(self):
        import adapt as a
        row = a.world(128)
        self.assertEqual(row,json.loads(Path("adapt.json").read_text())[0])
        x,y = a.data(128)
        y[64:256] = (y[64:256]+1)%4
        with patch.object(a,"data",return_value=(x,y)):
            changed = a.world(128)
        for key in ("test","calibration"):
            self.assertTrue(a.np.array_equal(a.np.array(changed[key])[:,:,:2],
                                             a.np.array(row[key])[:,:,:2]))
            self.assertNotEqual(changed[key],row[key])

    def test_followup(self):
        import adapt_check as c
        d=json.loads(Path("adapt_check.json").read_text())
        self.assertEqual(c.trial(160,c.np.array(d["transfer"])),d["rows"][0])
