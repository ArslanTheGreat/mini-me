"""Map audit pass 58 round 11: surface zone starts once and tweens to its own target volume (TEST ONLY)."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ZS = ROOT / "projects/hidden-gems/src/client/ZoneSoundscape.luau"
WL = ROOT / "projects/hidden-gems/src/server/Wildlife.luau"


class MapPass58Round11(unittest.TestCase):
    def test_fix(self):
        s = ZS.read_text(encoding="utf-8")
        self.assertIn("local function apply_surface_volume(zone)", s)
        apply_fn = s[s.index("local function apply_surface_volume(zone)"):s.index("local function start_zone(zone)")]
        self.assertIn("surface_volume(zone)", apply_fn)
        self.assertIn("FADE_SECONDS", apply_fn)
        refresh = s[s.index("local function refresh()"):s.index("function ZoneSoundscape.start()")]
        self.assertIn('if zone == "street" or zone == "indoor" then', refresh)
        self.assertIn("apply_surface_volume(zone)", refresh)
        start = s[s.index("local function start_zone(zone)"):s.index("local function refresh()")]
        self.assertIn("if sound and not sound.IsPlaying then", start)
        self.assertIn("plays[name] = (plays[name] or 0) + 1", start)


if __name__ == "__main__":
    unittest.main()
