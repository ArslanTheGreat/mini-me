"""Pass 47 round 08: Floating cards keep their own slot offsets and never fall back to slot 1 over slot 2 or 3."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass47_pin import ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, SERVER, MAP_SERVER, read, mirror


class T(unittest.TestCase):
    def test_companion_slots_do_not_overlap(self):
        src = read(COMP)
        mirror(self, COMP, MAP_COMP)
        trail = src[src.index("RunService.RenderStepped:Connect(function(dt)"):]
        self.assertIn("target = companionSlotCFrame(r, i) or target", trail)
        self.assertIn("if not target then\n\t\t\t\ttarget = companionSlotCFrame(r, 1) or target\n\t\t\tend", trail)
        self.assertLess(trail.index("target = companionSlotCFrame(r, i) or target"), trail.index("if not target then"))
        block = src[src.index("local OFFSETS = {"):src.index("local PHONE_OFFSET_X")]
        xs = [float(x) for x in __import__("re").findall(r"CFrame.new\(([0-9.]+),", block)]
        self.assertEqual(len(xs), 3)
        self.assertTrue(xs[0] < xs[1] < xs[2])
        for a, b in zip(xs, xs[1:]):
            self.assertGreaterEqual(b - a, 4.0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
