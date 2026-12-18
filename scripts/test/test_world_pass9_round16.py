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
            for name, body in (("stopWalk", stop), ("watch", watch)):
                self.assertIn("savedWalk = hum.WalkSpeed", body, f"{p} {name}")
                self.assertIn("else\n\t\t\tsavedWalk = FALLBACK_WALK\n\t\tend", body, f"{p} {name}")
                self.assertLess(body.index("savedWalk = hum.WalkSpeed"), body.index("savedWalk = FALLBACK_WALK"), f"{p} {name}")
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
