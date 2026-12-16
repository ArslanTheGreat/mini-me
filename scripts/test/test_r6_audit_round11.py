"""R6 rebuild audit round 11: fallback pickaxe head sits at the far end from the R6 fist.

Source checks plus Python geometry only. No Studio or Play run exists in this workspace.
"""

from __future__ import annotations

import math
import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
PICKAXE = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "Pickaxe.luau"
TIERS = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "PickaxeTiers.luau"


class R6Round11Audit(unittest.TestCase):
    def setUp(self) -> None:
        self.pickaxe = PICKAXE.read_text(encoding="utf-8")
        self.tiers = TIERS.read_text(encoding="utf-8")

    def test_fallback_head_is_welded_at_the_negative_x_end(self) -> None:
        head = self.pickaxe[self.pickaxe.index("local function fallbackHead(tool, handle)"):
                             self.pickaxe.index("-- One Tool per call, named for its tier")]
        self.assertIn("CFrame.new(-handle.Size.X / 2 + 0.22, 0, 0)", head)
        self.assertNotIn("CFrame.new(handle.Size.X / 2 - 0.22", head)
        self.assertIn("weld.Part0 = handle", head)
        self.assertIn("weld.Part1 = head", head)
        build = self.pickaxe[self.pickaxe.index("function Pickaxe.build(tier)"):]
        self.assertIn("fallbackHead(tool, handle)", build)

    def test_fallback_head_is_far_from_the_fist_and_clear_of_the_grip(self) -> None:
        length = float(re.search(r"PickaxeTiers\.TARGET_STUDS = ([\d.]+)", self.tiers).group(1))
        self.assertAlmostEqual(3.3, length)
        grip_from_centre = 0.5 - (0.10 / 0.857)
        fist_x = grip_from_centre * length
        head_x = -length / 2 + 0.22
        old_head_x = length / 2 - 0.22
        self.assertGreater(fist_x, 1.0, "the R6 fist closes on the +X butt side")
        self.assertLess(head_x, -1.0, "the fallback head is on the far -X side")
        self.assertGreater(abs(fist_x - head_x), 2.0,
                           "the head must sit about 2.7 studs from the fist, not inside it")
        self.assertLess(abs(fist_x - old_head_x), 0.5,
                        "the old +X position put the head at the fist")

    def test_grip_frames_still_put_the_r6_hand_at_the_butt_end(self) -> None:
        self.assertIn("local c1 = CFrame.new(Pickaxe.GRIP_FROM_CENTRE * size.X, 0, 0)", self.pickaxe)
        self.assertIn("Pickaxe.R6_HAND_OFFSET = Vector3.new(0, -0.82, 0)", self.pickaxe)
        self.assertIn("local c0 = CFrame.new(Pickaxe.gripOffset(hand)) * HAND_TO_HANDLE * CFrame.Angles(0, math.rad(Pickaxe.GRIP_TILT_DEG), 0)",
                      self.pickaxe)
        self.assertIn("CFrame.fromMatrix(Vector3.zero, Vector3.new(0, -1, 0), Vector3.new(1, 0, 0), Vector3.new(0, 0, 1))",
                      self.pickaxe)
        for gone in ("RightHand", "LeftHand", "UpperTorso", "LowerTorso", "LeftUpperLeg", "RightUpperLeg"):
            self.assertNotIn(gone, self.pickaxe)
        self.assertNotIn("SwingTrail", self.pickaxe)
        self.assertNotIn("Aura", self.pickaxe)


if __name__ == "__main__":
    unittest.main()
