"""Map audit pass 58 round 20: stop disconnects character and heartbeat, and pass 57 zone lines stay valid (TEST ONLY)."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ZS = ROOT / "projects/hidden-gems/src/client/ZoneSoundscape.luau"
WL = ROOT / "projects/hidden-gems/src/server/Wildlife.luau"


class MapPass58Round20(unittest.TestCase):
    def test_fix(self):
        s = ZS.read_text(encoding="utf-8")
        stop = s[s.index("function ZoneSoundscape.stop()"):]
        self.assertIn("respawnHold = false", stop)
        self.assertIn("connections", stop)
        self.assertIn("heartbeat:Disconnect()", stop)
        self.assertIn("started = false", stop)
        self.assertIn('local zone = if cinder then "cinder" elseif submerged then "abyss" else nil', s)
        self.assertIn("local ZONE_BEDS = {", s)
        self.assertIn('cinder = { "wind", "drip", "rumble" }', s)
        self.assertIn('abyss = { "ocean", "sonar" }', s)
        self.assertIn("local function ensure_bed(name: string): Sound?", s)
        self.assertIn("local function start_zone(zone)", s)
        self.assertIn("local function stop_sound(name)", s)


if __name__ == "__main__":
    unittest.main()
