"""DayCycle.setHour guards hour type before tonumber.

Fresh fault: setHour passed any hour value to tonumber, so a table or boolean hour errored before the finite clamp.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / 'projects/hidden-gems-beta/src/server/DayCycle.luau'
M = ROOT / 'projects/hidden-gems/Server/DayCycle.luau'


class T(unittest.TestCase):
    def test_set_hour_guards_type(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index('function DayCycle.setHour('):s.index('function DayCycle.start()')]
            self.assertIn('\tif type(hour) ~= "number" and type(hour) ~= "string" then\n\t\thour = 12\n\tend\n\tlocal raw = tonumber(hour) or 12', block, str(p))
            self.assertLess(block.index('\tif type(hour) ~= "number" and type(hour) ~= "string" then'), block.index('\tlocal raw = tonumber(hour) or 12'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
