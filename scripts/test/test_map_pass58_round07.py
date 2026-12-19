"""Map audit pass 58 round 7: indoor volume is strictly quieter than street volume (TEST ONLY)."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ZS = ROOT / "projects/hidden-gems/src/client/ZoneSoundscape.luau"
WL = ROOT / "projects/hidden-gems/src/server/Wildlife.luau"


class MapPass58Round07(unittest.TestCase):
    def test_fix(self):
        s = ZS.read_text(encoding="utf-8")
        street = re.search(r"local STREET_VOLUME = ([0-9.]+)", s)
        indoor = re.search(r"local INDOOR_VOLUME = ([0-9.]+)", s)
        self.assertIsNotNone(street)
        self.assertIsNotNone(indoor)
        self.assertLess(float(indoor.group(1)), float(street.group(1)))
        self.assertIn("local function surface_volume(zone)", s)
        self.assertIn("if zone == \"indoor\" then INDOOR_VOLUME else STREET_VOLUME", s)


if __name__ == "__main__":
    unittest.main()
