"""Source rules for the pickaxe swing on IKControl (pass 160).

The rig spawns with AnimationConstraint joints, so a script write to a joint is thrown away. The swing therefore
drives the arm with one IKControl on the Humanoid: it moves the hand to a target part and turns it. These rules
keep that route in the source, and keep the arc the owner asked for: cocked up and behind at the chamber, down
and in front at the contact, lower at the follow.
"""
from __future__ import annotations

import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
IK = SRC / "shared" / "PickaxeIK.luau"
SWING = SRC / "shared" / "PickaxeSwing.luau"
CLIP = SRC / "shared" / "PickaxeClip.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8")


class IKRouteTest(unittest.TestCase):
    def test_the_swing_builds_an_ik_control_first(self) -> None:
        source = text(SWING)
        self.assertIn('require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("PickaxeIK"))', source,
                      "PickaxeSwing does not load PickaxeIK")
        self.assertIn("local ik, why = PickaxeIK.attach(character)", source, "the swing never asks for an IK rig")
        self.assertLess(source.index("PickaxeIK.attach(character)"), source.index("LoadAnimation"),
                        "the animation track is built before IK is tried")

    def test_the_control_is_the_documented_chain(self) -> None:
        block = text(IK)
        self.assertIn("control.Type = Enum.IKControlType.Transform", block,
                      "a Position-only control cannot turn the pickaxe")
        self.assertIn("control.ChainRoot = upper", block, "the chain does not start at the upper arm")
        self.assertIn("control.EndEffector = hand", block, "the chain does not end at the hand")
        self.assertIn("control.Target = attachment", block, "the control has no goal to reach")
        self.assertIn("control.Parent = humanoid", block, "the control is not on the Humanoid")

    def test_every_swing_cleans_its_control(self) -> None:
        source = text(SWING)
        for hook in ("PickaxeIK.clear(character)",):
            self.assertIn(hook, source, "no swing path clears the IK control")
        # Pass 161: the loop ends through `release`, so three call sites cover every way a swing can end:
        # stop, release (the loop, the finish and the idle all use it) and forget (death and leaving).
        self.assertGreaterEqual(source.count("PickaxeIK.clear(character)"), 3,
                                "stop, release and forget do not all clear the control")
        block = text(IK)
        self.assertIn("state.control:Destroy()", block, "the control is never destroyed")
        self.assertIn("state.target:Destroy()", block, "the target part is never destroyed")


class ArcTest(unittest.TestCase):
    def rows(self) -> dict[int, tuple[float, float, float, float, float, float]]:
        block = text(IK)
        out = {}
        for frame, x, y, z, ax, ay, az in re.findall(
            r"frame = (\d+), pos = Vector3\.new\(([-\d.]+), ([-\d.]+), ([-\d.]+)\), "
            r"aim = Vector3\.new\(([-\d.]+), ([-\d.]+), ([-\d.]+)\)",
            block,
        ):
            out[int(frame)] = tuple(float(v) for v in (x, y, z, ax, ay, az))
        return out

    def test_the_chamber_is_up_and_behind(self) -> None:
        rows = self.rows()
        self.assertIn(4, rows, "the clip has no chamber row")
        x, y, z, ax, ay, az = rows[4]
        self.assertGreater(y, 1.0, "the chamber hand is not above the root")
        self.assertGreater(z, 0.0, "the chamber hand is not behind the root")
        self.assertGreater(ay, 0.0, "the chamber blade does not point up")

    def test_the_contact_is_forward_and_low(self) -> None:
        rows = self.rows()
        self.assertIn(7, rows, "the clip has no contact row")
        x, y, z, ax, ay, az = rows[7]
        self.assertLess(z, -1.0, "the contact hand is not in front of the root")
        self.assertLess(ay, 0.0, "the contact blade does not point down")

    def test_the_follow_is_lower_than_the_contact(self) -> None:
        rows = self.rows()
        self.assertIn(12, rows, "the clip has no follow row")
        self.assertLess(rows[12][1], rows[7][1], "the follow hand is not lower than the contact hand")

    def test_the_clip_is_twenty_frames_at_thirty(self) -> None:
        block = text(CLIP)
        self.assertIn("PickaxeClip.FPS = 30", block, "the clip is not at 30 fps")
        self.assertIn("PickaxeClip.LENGTH_FRAMES = 20", block, "the clip is not 20 frames")
        self.assertIn("PickaxeClip.CONTACT_FRAME = 7", block, "the contact is no longer frame 7")


if __name__ == "__main__":
    unittest.main()
