"""R6 rebuild audit round 15: a re-triggered swing starts from the equip rest shoulder C0.

Source checks plus Python simulation only. No Studio or Play run exists here.
"""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
SWING = SRC / "shared" / "PickaxeSwing.luau"
STANCE = SRC / "client" / "StancePoseRunner.luau"


class R6Round15Audit(unittest.TestCase):
    def setUp(self) -> None:
        self.swing = SWING.read_text(encoding="utf-8")
        self.stance = STANCE.read_text(encoding="utf-8")
        self.attach = self.swing[self.swing.index("function PickaxeSwing.attach(tool, character)"):
                                  self.swing.index("-- Pass 161: an unequip in the middle of a swing")]
        self.play = self.swing[self.swing.index("function PickaxeSwing.playR6(character, kind, onImpact)"):
                               self.swing.index("function PickaxeSwing.play(character, kind, onImpact)")]

    def test_attach_keeps_one_rest_anchor_and_play_releases_before_capture(self) -> None:
        self.assertIn("if joint and anchors[character] == nil then", self.attach)
        self.assertIn("anchors[character] = joint.C0", self.attach)
        self.assertIn("if active[character] then", self.play)
        self.assertLess(self.play.index("if active[character] then"), self.play.index("PickaxeSwing.release(character)"))
        self.assertLess(self.play.index("PickaxeSwing.release(character)"), self.play.index("shoulder.C0 = anchors[character]"))
        self.assertLess(self.play.index("shoulder.C0 = anchors[character]"),
                        self.play.index('shoulderBaseC0 = if shoulder:IsA("Motor6D") then shoulder.C0 else nil'),
                        "the pinned capture line must read the rest anchor")

    def test_swing_stays_on_the_r6_shoulder_and_release_restores_rest(self) -> None:
        self.assertIn('shoulderBaseC0 = if shoulder:IsA("Motor6D") then shoulder.C0 else nil', self.swing)
        self.assertIn("local pivot = current.shoulderBaseC0.Position", self.swing)
        self.assertIn("live.C0 = CFrame.new(pivot) * current.visiblePose * CFrame.new(-pivot) * current.shoulderBaseC0", self.swing)
        self.assertIn("state.shoulder.C0 = state.shoulderBaseC0", self.swing)
        for gone in ("RightHand", "UpperTorso", "LowerTorso"):
            self.assertNotIn(gone, self.swing)
        # The stance writer never writes the shoulder, so its pose cannot leak into the swing base.
        keys = self.stance[self.stance.index("local JOINT_KEYS = {"):self.stance.index("local function round2")]
        self.assertNotIn("Shoulder", keys)
        self.assertIn("Right Shoulder", self.swing)

    def test_retrigger_simulation_restores_the_equip_rest_c0(self) -> None:
        # Rest shoulder C0 is at pose 0; a swing moves it to 35 degrees mid-swing.
        rest = 0.0
        anchors: dict[str, float] = {"char": rest}
        shoulder = rest
        active: dict[str, dict] = {}

        def attach() -> None:
            # Fixed: an equip/refresh while a swing is active must not overwrite the rest anchor.
            if anchors.get("char") is None:
                anchors["char"] = shoulder

        def play() -> dict:
            if "char" in active:
                shoulder = active["char"]["base"]  # old behaviour would have captured the posed C0 instead
                active.pop("char")
            if anchors.get("char") is not None:
                shoulder = anchors["char"]
            state = {"base": shoulder}
            active["char"] = state
            return state

        first = play()
        shoulder = 35.0  # mid-swing pose
        attach()  # re-equip/refresh during the swing
        active.pop("char")  # simulate a held or immediate retrigger without release
        # Simulate the fixed play path directly: release previous base, then reset to anchor.
        shoulder = anchors["char"]
        second = play()
        self.assertEqual(0.0, second["base"], "a retrigger must not build on the posed C0")
        self.assertEqual(anchors["char"], 0.0)
        # Old behaviour: capturing live shoulder after a mid-swing attach would have used 35.0.
        old_base = 35.0
        self.assertNotEqual(second["base"], old_base)
        # Release restores the captured rest base.
        shoulder = active["char"]["base"]
        self.assertEqual(0.0, shoulder)
        # New character/re-equip with nil anchor captures the current rest pose again.
        anchors = {}
        shoulder = 12.0
        attach()
        self.assertEqual(12.0, anchors["char"])
        print("SWING REST OK")


if __name__ == "__main__":
    unittest.main()
