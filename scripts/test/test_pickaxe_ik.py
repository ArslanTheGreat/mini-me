"""Source rules for the R6-only pickaxe swing.

The player rig is stock R6: one arm block (`Right Arm`) on the `Right Shoulder` Motor6D under the
Torso. The old IKControl route and its per-frame target arc are gone; `PickaxeIK` is a disabled R6
stub and `PickaxeSwing.playR6` drives the R6 shoulder keys from `PickaxeClip` directly. The arc
checks below read the same R6 keys the swing plays: chamber up, contact forward and low, follow lower.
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

KEY_ROW = re.compile(
    r"\{ frame = (\d+), RightShoulder = (-?[\d.]+), RightShoulderRoll = (-?[\d.]+), "
    r"RightElbow = (-?[\d.]+), Waist = (-?[\d.]+) \}"
)


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8")


class IKRouteTest(unittest.TestCase):
    def test_the_swing_does_not_start_an_ik_control(self) -> None:
        source = text(SWING)
        self.assertNotIn('WaitForChild("PickaxeIK")', source, "R6 swing must not load the old IK route")
        self.assertNotIn("PickaxeIK.attach", source, "the swing never starts an IK rig")
        self.assertNotIn("IKControl", source, "no IKControl on the R6 player path")
        self.assertIn("function PickaxeSwing.playR6(character, kind, onImpact)", source)
        self.assertIn("local shoulder = r6JointOf(character, PickaxeClip.R6_SHOULDER)", source)

    def test_the_ik_module_is_a_disabled_r6_stub(self) -> None:
        block = text(IK)
        self.assertIn("PickaxeIK.ENABLED = false", block)
        self.assertIn('PickaxeIK.CHAIN = { "Right Arm" }', block)
        self.assertIn("function PickaxeIK.attach(character)", block)
        self.assertIn('return nil, "disabled: R6 swing uses PickaxeSwing.playR6"', block)
        for forbidden in ("R15", "IKControlType", "AnimationConstraint", "UpperArm", "LowerArm", "RightHand"):
            self.assertNotIn(forbidden, block, "R6 IK stub must not carry " + forbidden)

    def test_every_swing_cleans_its_control(self) -> None:
        source = text(SWING)
        for hook in ("function PickaxeSwing.release(character)", "function PickaxeSwing.stop(character)",
                     "local function forget(character)"):
            self.assertIn(hook, source, "a swing end path is missing")
        self.assertIn("PickaxeSwing.release(character)", source)
        self.assertIn("humanoid.Died:Connect(function()", source)
        self.assertIn("player.CharacterRemoving:Connect(function()", source)
        # The disabled stub still clears any old target or control left on a character.
        block = text(IK)
        self.assertIn("target:Destroy()", block, "the stub never clears the old target")
        self.assertIn("control:Destroy()", block, "the stub never clears the old control")


class ArcTest(unittest.TestCase):
    def rows(self) -> dict[int, dict[str, float]]:
        block = text(CLIP)
        cap = float(re.search(r"PickaxeClip\.PITCH_CAP_DEG = (\d+)", block).group(1))
        root_cap = float(re.search(r"PickaxeClip\.ROOT_CAP_DEG = (\d+)", block).group(1))
        out = {}
        for frame, shoulder, roll, elbow, waist in KEY_ROW.findall(block):
            shoulder, roll, elbow, waist = (float(v) for v in (shoulder, roll, elbow, waist))
            pitch = max(-cap, min(cap, shoulder))
            out[int(frame)] = {
                "pitch": pitch,
                "roll": roll,
                "elbow": elbow,
                "waist": waist,
                "root": max(-root_cap, min(root_cap, waist)),
            }
        return out

    def test_the_chamber_is_up_and_behind(self) -> None:
        rows = self.rows()
        self.assertIn(4, rows, "the clip has no chamber row")
        self.assertGreater(rows[4]["pitch"], 0.0, "the chamber shoulder is not raised")
        self.assertEqual(0.0, rows[4]["roll"], "the chamber roll should be neutral")
        self.assertEqual(0.0, rows[4]["root"], "the chamber waist should be neutral")

    def test_the_contact_is_forward_and_low(self) -> None:
        rows = self.rows()
        self.assertIn(7, rows, "the clip has no contact row")
        self.assertLess(rows[7]["pitch"], 0.0, "the contact shoulder is not down")
        self.assertLess(rows[7]["roll"], 0.0, "the contact roll is not across the body")
        self.assertGreater(rows[7]["root"], 0.0, "the contact waist does not turn in")

    def test_the_follow_holds_the_clip_shoulder_pitch(self) -> None:
        rows = self.rows()
        self.assertIn(12, rows, "the clip has no follow row")
        self.assertEqual(60.0, rows[4]["pitch"], "windup shoulder pitch is the clip's +60")
        self.assertEqual(-30.0, rows[7]["pitch"], "contact shoulder pitch is the clip's -30")
        self.assertEqual(-30.0, rows[12]["pitch"], "follow shoulder pitch is the clip's -30")
        self.assertGreater(rows[12]["root"], 0.0, "the follow waist does not stay turned")

    def test_the_clip_is_twenty_frames_at_thirty(self) -> None:
        block = text(CLIP)
        self.assertIn("PickaxeClip.FPS = 30", block, "the clip is not at 30 fps")
        self.assertIn("PickaxeClip.LENGTH_FRAMES = 20", block, "the clip is not 20 frames")
        self.assertIn("PickaxeClip.CONTACT_FRAME = 7", block, "the contact is no longer frame 7")


if __name__ == "__main__":
    unittest.main()
