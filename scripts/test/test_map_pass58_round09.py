"""Map audit pass 58 round 9: surface chooses indoor at the bench and street outside (TEST ONLY)."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ZS = ROOT / "projects/hidden-gems/src/client/ZoneSoundscape.luau"
WL = ROOT / "projects/hidden-gems/src/server/Wildlife.luau"


class MapPass58Round09(unittest.TestCase):
    def test_fix(self):
        s = ZS.read_text(encoding="utf-8")
        refresh = s[s.index("local function refresh()"):s.index("function ZoneSoundscape.start()")]
        self.assertIn('zone = if inside_bench(point) then "indoor" else "street"', refresh)
        self.assertIn("elseif not zone then", refresh)
        self.assertIn("inside_bench(point)", refresh)


if __name__ == "__main__":
    unittest.main()
