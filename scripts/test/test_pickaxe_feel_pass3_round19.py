"""Pickaxe feel pass 3 round 19: impact bar tween is cancelled on the next hit (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round19BarTween(unittest.TestCase):
    def test_bar_tween_cancel_and_token_guard(self):
        c = code(CLIENT)
        self.assertIn("barTween = nil,", c)
        fn = c[c.index("local function impactFrameFlash"):c.index("local function shake")]
        self.assertIn("if state.barTween then", fn)
        self.assertIn("state.barTween:Cancel()", fn)
        self.assertIn("state.barTween = nil", fn)
        self.assertIn("state.barTween = TweenService:Create(impactBar", fn)
        self.assertIn("state.barTween:Play()", fn)
        self.assertLess(fn.index("state.barTween:Cancel()"), fn.index("state.barTween = TweenService:Create(impactBar"))
        look = c[c.index("local function clearLook()"):c.index("local function pickNow()")]
        self.assertIn("if state.barTween then", look)
        self.assertIn("state.barTween:Cancel()", look)
        self.assertIn("state.barTween = nil", look)
if __name__ == "__main__":
    unittest.main()
