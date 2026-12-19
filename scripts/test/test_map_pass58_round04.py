"""Map audit pass 58 round 4: refresh starts only the resolved zone once after stopping the old one (TEST ONLY)."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ZS = ROOT / "projects/hidden-gems/src/client/ZoneSoundscape.luau"
WL = ROOT / "projects/hidden-gems/src/server/Wildlife.luau"


class MapPass58Round04(unittest.TestCase):
    def test_fix(self):
        s = ZS.read_text(encoding="utf-8")
        refresh = s[s.index("local function refresh()"):s.index("function ZoneSoundscape.start()")]
        self.assertIn("if zone ~= activeZone then", refresh)
        self.assertEqual(refresh.count("start_zone(zone)"), 1)
        self.assertIn("stop_zone(activeZone)", refresh)
        self.assertLess(refresh.index("stop_zone(activeZone)"), refresh.index("start_zone(zone)"))
        self.assertIn("border_zone(point)", refresh)


if __name__ == "__main__":
    unittest.main()
