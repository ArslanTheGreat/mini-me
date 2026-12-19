"""World pass 9 round 16: TalkBox saves a finite fallback walk speed when the current speed is invalid."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "TalkBox.luau"
M = ROOT / "projects" / "hidden-gems" / "Client" / "TalkBox.luau"


class T(unittest.TestCase):
    def test_stop_walk_and_watch_save_fallback_18(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn("local FALLBACK_WALK = 18", s, str(p))
            stop = s[s.index("local function stopWalk()"):s.index("local function giveWalkBack()")]
            watch = s[s.index("local function watch()"):s.index("\tlocal vp = viewport()", s.index("local function watch()"))]
            # NPC pass 17 round 12 (ba3e6dfb5) reads WalkSpeed inside pcall in stopWalk.
            self.assertIn("local okSpeed, speed = pcall(function()", stop, f"{p} stopWalk")
            self.assertIn("return hum.WalkSpeed", stop, f"{p} stopWalk")
            self.assertIn("if okSpeed and type(speed) == \"number\" and speed == speed and speed > 0 and speed ~= math.huge and speed ~= -math.huge then", stop, f"{p} stopWalk")
            for name, body, saved in (("stopWalk", stop, "savedWalk = speed"), ("watch", watch, "savedWalk = speed")):
                self.assertIn("local okSpeed, speed = pcall(function()", body, f"{p} {name}")
                self.assertIn("return hum.WalkSpeed", body, f"{p} {name}")
                self.assertIn(saved, body, f"{p} {name}")
                self.assertIn("else\n\t\t\tsavedWalk = FALLBACK_WALK\n\t\tend", body, f"{p} {name}")
                self.assertLess(body.index(saved), body.index("savedWalk = FALLBACK_WALK"), f"{p} {name}")
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
