"""R6 rebuild audit round 20: swing release keeps a stance WalkSpeed change made during the swing.

Source checks plus Python simulation only. No Studio or Play run exists here.
"""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
SWING = SRC / "shared" / "PickaxeSwing.luau"
STANCE = SRC / "client" / "StancePoseRunner.luau"


def release_swing(state: dict, hum: dict) -> None:
    """Mirror of the round 20 release block."""
    state["sit"] = hum["Sit"] is True
    state["platformStand"] = hum["PlatformStand"] is True
    state["walkSpeed"] = hum["WalkSpeed"]
    state["jumpPower"] = hum["JumpPower"]
    hum["Sit"] = state["sit"] is True
    hum["PlatformStand"] = state["platformStand"] is True
    if state["walkSpeed"]:
        hum["WalkSpeed"] = state["walkSpeed"]
    if state["jumpPower"]:
        hum["JumpPower"] = state["jumpPower"]


class R6Round20Audit(unittest.TestCase):
    def setUp(self) -> None:
        self.swing = SWING.read_text(encoding="utf-8")
        self.stance = STANCE.read_text(encoding="utf-8")

    def test_release_reads_live_humanoid_fields_before_putting_them_back(self) -> None:
        release = self.swing[self.swing.index("function PickaxeSwing.release(character)"):
                             self.swing.index("function PickaxeSwing.attach(tool, character)")]
        live = release.index("state.walkSpeed = hum.WalkSpeed")
        put = release.index("hum.WalkSpeed = state.walkSpeed")
        self.assertLess(live, put, "live walk speed must replace the swing-start snapshot before restore")
        self.assertLess(release.index("state.jumpPower = hum.JumpPower"), release.index("hum.JumpPower = state.jumpPower"))
        self.assertLess(release.index("state.sit = hum.Sit == true"), release.index("hum.Sit = startedSitting"))
        self.assertLess(release.index("state.platformStand = hum.PlatformStand == true"),
                        release.index("hum.PlatformStand = startedFrozen"))
        self.assertEqual(1, self.swing.count("hum.WalkSpeed ="),
                         "the swing still never writes a new walk speed; only the guarded restore line exists")
        self.assertIn("hum.CameraOffset = Vector3.zero", release)

    def test_a_crouch_started_mid_swing_keeps_its_speed_on_release(self) -> None:
        # Stand at swing start: speed 18. Mid-swing the player crouches: PlayerMoves sets speed 10.
        state = {"sit": False, "platformStand": False, "walkSpeed": 18, "jumpPower": 50}
        hum = {"Sit": False, "PlatformStand": False, "WalkSpeed": 10, "JumpPower": 50}
        release_swing(state, hum)
        self.assertEqual(10, hum["WalkSpeed"], "release restored the stale standing speed over crouch")
        self.assertEqual(10, state["walkSpeed"], "release keeps the live speed, not the swing-start snapshot")
        # And a stand-up during the swing keeps the standing speed instead of the crouch snapshot.
        state = {"sit": False, "platformStand": False, "walkSpeed": 10, "jumpPower": 50}
        hum = {"Sit": False, "PlatformStand": False, "WalkSpeed": 18, "JumpPower": 50}
        release_swing(state, hum)
        self.assertEqual(18, hum["WalkSpeed"], "release restored the stale crouch speed over standing")

    def test_stance_keeps_its_speed_writer_and_swing_stays_on_the_shoulder(self) -> None:
        self.assertNotIn("WalkSpeed =", self.stance,
                         "StancePoseRunner must stay a pose-only writer; PlayerMoves owns stance speed")
        self.assertNotIn("Shoulder", self.stance[self.stance.index("local JOINT_KEYS = {"):
                                             self.stance.index("local function round2")],
                         "the stance writer must not touch the swing shoulder")
        self.assertIn('if state.shoulderBaseC0 then', self.swing)
        self.assertIn("hum.WalkSpeed = state.walkSpeed", self.swing)
        self.assertIn("if state.walkSpeed then", self.swing)


if __name__ == "__main__":
    unittest.main()
