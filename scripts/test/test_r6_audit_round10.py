"""R6 rebuild audit round 10: all eight pickaxe tiers feed swing timing and contact stays on frame 7.

Source checks plus Python math only. No Studio or Play run exists in this workspace.
"""

from __future__ import annotations

import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
PICKAXE = SRC / "shared" / "Pickaxe.luau"
LADDER = SRC / "shared" / "PickaxeLadder.luau"
CLIP = SRC / "shared" / "PickaxeClip.luau"
SWING = SRC / "shared" / "PickaxeSwing.luau"
MINING = SRC / "server" / "PhysicalMining.luau"
MINE_CLIENT = SRC / "client" / "MineLifeClient.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class R6Round10Audit(unittest.TestCase):
    def setUp(self) -> None:
        self.pickaxe = PICKAXE.read_text(encoding="utf-8")
        self.ladder = LADDER.read_text(encoding="utf-8")
        self.clip = CLIP.read_text(encoding="utf-8")
        self.swing = SWING.read_text(encoding="utf-8")
        self.mining = MINING.read_text(encoding="utf-8")
        self.mine = MINE_CLIENT.read_text(encoding="utf-8")

    def test_tool_cooldown_and_all_eight_tier_gaps(self) -> None:
        self.assertIn('tool:SetAttribute("Cooldown", record.gap or PickaxeTiers.HIT_INTERVAL)', self.pickaxe)
        cooldown = self.pickaxe[self.pickaxe.index("function Pickaxe.cooldown(tier)"):
                                self.pickaxe.index("function Pickaxe.triangles(tier)")]
        self.assertIn("local record = PickaxeTiers.byKey(tier)", cooldown)
        self.assertIn("record = PickaxeTiers.forPick(tier)", cooldown)
        self.assertIn("local gap = record and record.gap", cooldown)
        self.assertIn('if type(gap) ~= "number" or gap ~= gap or gap <= 0 or math.abs(gap) == math.huge then', cooldown)
        self.assertIn("local fallback = tonumber(PickaxeTiers.HIT_INTERVAL)", cooldown)
        self.assertIn("return fallback", cooldown)
        self.assertIn("return 0.66", cooldown)
        self.assertIn("for i = 1, #GAP do", self.mining)
        self.assertIn("TOOL[i] = { gap = GAP[i]", self.mining)
        self.assertIn("local index = math.clamp(math.floor(pick), 1, #TOOL)", self.mining)
        self.assertIn("math.clamp(math.floor(p), 1, PickaxeTiers.MAX_TIER)", self.mine)

    def test_ladder_gaps_run_from_wood_to_uranium_and_not_the_old_base_flat(self) -> None:
        rows = re.findall(
            r'key = "(\w+)".*?speed = ([\d.]+), gap = ([\d.]+)', self.ladder)
        self.assertEqual(["wood", "stone", "copper", "iron", "gold", "crystal", "obsidian", "uranium"],
                         [row[0] for row in rows])
        gaps = [float(row[2]) for row in rows]
        self.assertEqual(8, len(gaps))
        self.assertAlmostEqual(0.900, gaps[0])
        self.assertAlmostEqual(0.703, gaps[-1])
        self.assertLess(gaps[5], gaps[4], "crystal must swing sooner than gold")
        self.assertLess(gaps[6], gaps[5], "obsidian must swing sooner than crystal")
        self.assertLess(gaps[7], gaps[6], "uranium must swing sooner than obsidian")
        self.assertAlmostEqual(0.900, float(re.search(r"GAP_BASE = ([\d.]+)", self.ladder).group(1)))
        self.assertGreater(gaps[7], float(re.search(r"GAP_MIN = ([\d.]+)", self.ladder).group(1)),
                           "the uranium gap stays past the clip and the floor")
        self.assertNotIn("math.clamp(math.floor(pick), 1, 5)", self.mining)

    def test_every_pattern_swing_keeps_contact_frame_seven_on_the_r6_arm(self) -> None:
        self.assertIn("PickaxeClip.PATTERN_CONTACT_FRAMES = { 7, 7, 7 }", self.clip)
        self.assertEqual(3, len(re.findall(r"contactFrame = 7,", self.clip)))
        times = re.findall(r"contactTime = 7 / PickaxeClip\.FPS,", self.clip)
        self.assertEqual(3, len(times))
        for value in times:
            self.assertEqual("contactTime = 7 / PickaxeClip.FPS,", value)
        self.assertIn("state.elapsed >= (state.contactTime or PickaxeClip.CONTACT_TIME) - PickaxeSwing.CLOCK_EPS and not state.fired",
                      self.swing)
        self.assertIn("local pose = PickaxeClip.sampleStrikeR6(state.swingStage or 1, state.elapsed)", self.swing)
        self.assertIn("live.C0 = CFrame.new(pivot) * current.visiblePose * CFrame.new(-pivot) * current.shoulderBaseC0",
                      self.swing)
        self.assertNotIn("live.Transform", self.swing)
        self.assertIn("local tier = pickTier()", self.mine)


if __name__ == "__main__":
    unittest.main()
