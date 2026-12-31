import importlib.util
import json
from pathlib import Path
import unittest


@unittest.skipUnless(importlib.util.find_spec("numpy"), "Study 11 needs NumPy")
class Conflicts(unittest.TestCase):
    def test_replay(self):
        from preparation import conflicts
        data = conflicts.report()
        self.assertEqual(data, json.loads(Path("preparation/conflicts.json").read_text()))
        old = json.loads(Path("preparation/audit.json").read_text())["1"]["worlds"]
        for a,b in zip(old, data["16"]["worlds"], strict=True):
            self.assertEqual(a["paired"], b["flag"] + b["clear"])
            self.assertEqual(a["excluded"], b["flag_hit"] + b["clear_hit"])

    def test_endpoint(self):
        from preparation.conflicts import flags
        self.assertEqual(flags([(1,2,0),(1,3,1),(4,2,2),(4,3,3)],1,2), {1,2})
