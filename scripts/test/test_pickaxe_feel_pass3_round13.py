"""Pickaxe feel pass 3 round 13: impact frame and bar hold scale by stage (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round13FrameHold(unittest.TestCase):
    def test_impact_frame_hold_by_stage(self):
        c = code(CLIENT)
        fn = c[c.index("local function impactFrameFlash"):c.index("local function shake")]
        self.assertIn("local swing = Juice.swingFeel(stage)", fn)
        self.assertIn("local frameHold = math.clamp(finiteNumber(swing and swing.frameHold, 1), 0.75, 1.35)", fn)
        self.assertIn("seconds = seconds * frameHold", fn)
        self.assertIn('local barSeconds = Juice.linger("impactBarSeconds", 0.14) * frameHold', fn)
        self.assertLess(fn.index("seconds = seconds * frameHold"), fn.index("impactFrame.Visible = true"))
if __name__ == "__main__":
    unittest.main()
