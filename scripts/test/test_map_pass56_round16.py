"""Map audit pass 56 round 16: ZoneLight stop lifecycle missing (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FILES = [ROOT / "projects/hidden-gems-beta/src/server/ZoneLight.luau", ROOT / "projects/hidden-gems/Server/ZoneLight.luau"]

class MapPass56Round16(unittest.TestCase):
    def test_fix(self):
        for p in FILES:
            s = p.read_text(encoding="utf-8")
            self.assertIn('function ZoneLight.stop()', s, str(p))
            self.assertIn('connection:Disconnect()', s, str(p))
            self.assertIn('workspace:SetAttribute("HG_ZoneLight", nil)', s, str(p))
            self.assertIn('workspace:SetAttribute(ZoneLight.DARK_ATTRIBUTE, nil)', s, str(p))
        self.assertEqual(FILES[0].read_text(encoding="utf-8"), FILES[1].read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
