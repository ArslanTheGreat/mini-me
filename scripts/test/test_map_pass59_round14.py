"""Map audit pass 59 round 14 (TEST ONLY)."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ZS = ROOT / "projects/hidden-gems/src/client/ZoneSoundscape.luau"
WL = ROOT / "projects/hidden-gems/src/server/Wildlife.luau"
TD = ROOT / "projects/hidden-gems/Server/TravelDoors.luau"
CAP58 = ROOT / "captures/map-audit-pass58"
CAP59 = ROOT / "captures/map-audit-pass59"


class MapPass59Round14(unittest.TestCase):
    def test_fix(self):
        s = WL.read_text(encoding="utf-8")
        update = s[s.index("local function update(delta: number)"):s.index("local Wildlife = {}")]
        self.assertIn("state.model:PivotTo(cf)", update)
        self.assertIn("if state.sound and state.sound.Sync then", update)
        self.assertIn("state.sound:Sync(position, state.range)", update)
        self.assertLess(update.index("state.model:PivotTo(cf)"), update.index("state.sound:Sync(position, state.range)"))
        self.assertLess(update.index("state.sound:Sync(position, state.range)"), update.index("if state.sound then\n\t\t\tif not inZone then"))


if __name__ == "__main__":
    unittest.main()
