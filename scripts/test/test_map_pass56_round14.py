"""Map audit pass 56 round 14: ZoneLight start marks HG_ZoneLight before measure succeeds (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FILES = [ROOT / "projects/hidden-gems-beta/src/server/ZoneLight.luau", ROOT / "projects/hidden-gems/Server/ZoneLight.luau"]

class MapPass56Round14(unittest.TestCase):
    def test_fix(self):
        for p in FILES:
            s = p.read_text(encoding="utf-8")
            self.assertIn('local okMeasure, measured = pcall(function()', s, str(p))
            self.assertIn('areas = if okMeasure and type(measured) == "table" then measured else {}', s, str(p))
            self.assertIn('connection = RunService.Heartbeat:Connect(function(dt)', s, str(p))
            self.assertIn('workspace:SetAttribute("HG_ZoneLight", true)', s, str(p))
            self.assertNotIn('workspace:SetAttribute("HG_ZoneLight", true)\n\tdayCycle = DayCycle', s, str(p))
            self.assertGreater(s.index('workspace:SetAttribute("HG_ZoneLight", true)'), s.index("connection = RunService.Heartbeat:Connect(function(dt)"))
        self.assertEqual(FILES[0].read_text(encoding="utf-8"), FILES[1].read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
