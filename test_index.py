"""Check public reading paths and study references without running experiments."""
import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parent
INDEX = json.loads((ROOT / "studies.json").read_text(encoding="utf-8"))


def paths(node):
    if isinstance(node, dict):
        for value in node.values():
            yield from paths(value)
    elif isinstance(node, list):
        for value in node:
            yield from paths(value)
    elif isinstance(node, str) and node.endswith((".md", ".py", ".json", ".html", ".png", ".txt")):
        yield node


class IndexTests(unittest.TestCase):
    def test_artifacts(self):
        for name in paths(INDEX):
            with self.subTest(path=name):
                self.assertTrue((ROOT / name).is_file())

    def test_reading_paths(self):
        ids = [row["id"] for row in INDEX["studies"]]
        self.assertEqual(ids, [f"{i:02}" for i in range(len(ids))])
        covered = {i for path in INDEX["reading_paths"] for i in path["studies"]}
        self.assertEqual(covered, set(ids))

    def test_tables(self):
        for name in ("README.md", "EVIDENCE.md", "IDENTIFIABILITY.md"):
            with self.subTest(document=name):
                ids = []
                for line in (ROOT / name).read_text(encoding="utf-8").splitlines():
                    if not line.startswith("| ["):
                        continue
                    cell = line.split("|")[1]
                    endpoints = re.findall(r"\[(\d\d)[^\]]*\]\(([^)]+)\)", cell)
                    if not endpoints:
                        continue
                    # The evidence table groups some consecutive studies.
                    lo, hi = int(endpoints[0][0]), int(endpoints[-1][0])
                    ids.extend(range(lo, hi+1))
                    for i, dest in endpoints:
                        self.assertTrue((ROOT / dest.split("#")[0]).is_file())
                        if name == "README.md":
                            self.assertEqual(dest, INDEX["studies"][int(i)]["document"])
                self.assertEqual(ids, list(range(len(INDEX["studies"]))))
