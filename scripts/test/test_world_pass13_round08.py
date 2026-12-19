"""World pass 13 round 8: HudClient.placeStrip guards a non-table panel argument.

Fresh fault: placeStrip(p) read p.resources straight away, so a nil or non-table panel passed to
the layout binder errored before H.pinLeft could run.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "HudClient.luau"
M = ROOT / "projects" / "hidden-gems" / "Client" / "HudClient.luau"


class T(unittest.TestCase):
    def test_place_strip_guards_non_table(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("local function placeStrip(p)"):s.index("H.bind(bar,placeStrip)")]
            guard = 'if type(p) ~= "table" then\n\t\treturn\n\tend'
            self.assertIn(guard, block, str(p))
            self.assertIn("H.pinLeft(strip,p.resources)", block, str(p))
            self.assertLess(block.index(guard), block.index("H.pinLeft(strip,p.resources)"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
