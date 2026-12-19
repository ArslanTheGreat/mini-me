"""Map audit pass 58 round 17: ZoneSoundscape binds CharacterAdded and CharacterRemoving once in start (TEST ONLY)."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ZS = ROOT / "projects/hidden-gems/src/client/ZoneSoundscape.luau"
WL = ROOT / "projects/hidden-gems/src/server/Wildlife.luau"


class MapPass58Round17(unittest.TestCase):
    def test_fix(self):
        s = ZS.read_text(encoding="utf-8")
        self.assertIn("local connections = {}", s)
        self.assertIn("local heartbeat = nil", s)
        start = s[s.index("function ZoneSoundscape.start()"):s.index("function ZoneSoundscape.stop()")]
        self.assertIn("player.CharacterAdded", start)
        self.assertIn("player.CharacterRemoving", start)
        self.assertIn("if started then", start)
        self.assertIn("connections", start)


if __name__ == "__main__":
    unittest.main()
