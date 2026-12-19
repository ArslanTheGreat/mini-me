"""Map audit pass 58 round 18: respawn holds the active bed while dead and refreshes on CharacterAdded (TEST ONLY)."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ZS = ROOT / "projects/hidden-gems/src/client/ZoneSoundscape.luau"
WL = ROOT / "projects/hidden-gems/src/server/Wildlife.luau"


class MapPass58Round18(unittest.TestCase):
    def test_fix(self):
        s = ZS.read_text(encoding="utf-8")
        self.assertIn("local respawnHold = false", s)
        start = s[s.index("function ZoneSoundscape.start()"):s.index("function ZoneSoundscape.stop()")]
        remove = start[start.index("player.CharacterRemoving"):]
        add = start[start.index("player.CharacterAdded"):start.index("heartbeat = RunService.Heartbeat") if "heartbeat = RunService.Heartbeat" in start else len(start)]
        self.assertIn("respawnHold = true", remove)
        self.assertIn("respawnHold = false", add)
        self.assertIn("refresh()", add)
        refresh = s[s.index("local function refresh()"):s.index("function ZoneSoundscape.start()")]
        self.assertTrue(refresh.lstrip().startswith("local function refresh()"))
        body = refresh[refresh.index("\n") + 1:]
        self.assertIn("if respawnHold then", body)
        self.assertIn("return", body[body.index("if respawnHold then"):body.index("end", body.index("if respawnHold then")) + 3])


if __name__ == "__main__":
    unittest.main()
