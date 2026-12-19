"""Map audit pass 58 round 19: CharacterAdded refresh reuses the same zone without stop or second Play (TEST ONLY)."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ZS = ROOT / "projects/hidden-gems/src/client/ZoneSoundscape.luau"
WL = ROOT / "projects/hidden-gems/src/server/Wildlife.luau"


class MapPass58Round19(unittest.TestCase):
    def test_fix(self):
        s = ZS.read_text(encoding="utf-8")
        start = s[s.index("function ZoneSoundscape.start()"):s.index("function ZoneSoundscape.stop()")]
        self.assertIn("player.CharacterAdded", start)
        self.assertIn("respawnHold = false", start)
        self.assertLess(start.index("respawnHold = false"), start.index("refresh()", start.index("respawnHold = false")))
        refresh = s[s.index("local function refresh()"):s.index("function ZoneSoundscape.start()")]
        self.assertIn("if zone ~= activeZone then", refresh)
        self.assertNotIn('Instance.new("Sound")', refresh)
        self.assertNotIn(":Destroy()", refresh)
        self.assertNotIn(":Play()", refresh)
        start_zone = s[s.index("local function start_zone(zone)"):s.index("local function refresh()")]
        self.assertIn("if sound and not sound.IsPlaying then", start_zone)
        self.assertIn("heartbeat = RunService.Heartbeat:Connect", s)


if __name__ == "__main__":
    unittest.main()
