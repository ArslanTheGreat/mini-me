"""World pass 17 round 10: RusticLook.lanternAt guards a nil lantern pane before the light parent."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / 'projects/hidden-gems-beta/src/server/RusticLook.luau'
M = ROOT / 'projects/hidden-gems/Server/RusticLook.luau'


class T(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            body = s[s.index("local function lanternAt(cf, parent, big)"):s.index("local function brazierAt")]
            self.assertIn('local pane = part("Lantern pane"', body, str(p))
            self.assertIn('if not pane then\n\t\treturn post\n\tend', body, str(p))
            self.assertLess(body.index("if not pane then"), body.index("light.Parent = pane"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
