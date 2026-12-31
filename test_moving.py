import json
from pathlib import Path
import unittest

import moving as m


class Moving(unittest.TestCase):
    def test_table(self):
        self.assertEqual(m.report(), json.loads(Path(__file__).with_name("moving.json").read_text()))

    def test_independent_fixed_horizon(self):
        # Integer shift register and a fixed horizon, independent of cycle detection.
        for n in (1, 3, 5, 7, 9):
            count = 0
            mask = (1 << n) - 1
            for h, w in m.cases(n):
                reg = int("".join(map(str, h[1:] + w[:1])), 2)
                visited = set()
                for _ in range(n + 1):
                    j = int(reg.bit_count() > n // 2)
                    visited.add(j)
                    reg = ((reg << 1) | w[j+1]) & mask
                probes, known = m.run(h, w)
                self.assertEqual(set(probes), visited)
                self.assertEqual(None not in known, w[1 + probes[0]] != probes[0])
                count += len(visited) == 2
            self.assertEqual(count, 2 ** (n + 2))

    def test_controls(self):
        for h, w in m.cases(3):
            base = m.run(h, w)
            self.assertEqual(base, m.run(h, w, "decoded"))
            self.assertNotEqual(None in base[1], None in m.run(h, w, "invert")[1])
            self.assertEqual(m.run(h, w, "explore")[1], w)
            self.assertEqual(m.run(h, w, "frozen")[1].count(None), 1)
            self.assertEqual(m.run(h, w, "blind")[1].count(None), 2 if w[0] else base[1].count(None))
            for p in m.POLICIES:
                probes, known = m.run(h, w, p)
                self.assertEqual(known, (w[0], *(w[i+1] if i in probes else None for i in range(2))))

    def test_order(self):
        self.assertEqual(m.run((0,1,1), (0,0,0))[1], (0,0,0))
        self.assertEqual(m.run((1,0,1), (0,0,0))[1], (0,0,None))

    def test_invalid(self):
        for h in [(), (0,1), (2,)]:
            with self.assertRaises(ValueError):
                m.run(h, (0,0,0))
