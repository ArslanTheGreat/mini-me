"""Map audit pass 58 round 10: entering indoor fades the street bed out instead of hard stopping it (TEST ONLY)."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ZS = ROOT / "projects/hidden-gems/src/client/ZoneSoundscape.luau"
WL = ROOT / "projects/hidden-gems/src/server/Wildlife.luau"


class MapPass58Round10(unittest.TestCase):
    def test_fix(self):
        s = ZS.read_text(encoding="utf-8")
        self.assertIn("local function fade_street_out()", s)
        fade = s[s.index("local function fade_street_out()"):s.index("local function surface_volume(zone)")]
        self.assertIn("tween_volume(sound, 0, FADE_SECONDS)", fade)
        self.assertIn('if activeZone ~= "street" then', fade)
        self.assertIn('stop_sound("street")', fade)
        refresh = s[s.index("local function refresh()"):s.index("function ZoneSoundscape.start()")]
        self.assertIn('if activeZone and not (activeZone == "street" and zone == "indoor") then', refresh)
        self.assertIn("fade_street_out()", refresh)
        self.assertNotIn("task.delay(0.65", s)


if __name__ == "__main__":
    unittest.main()
