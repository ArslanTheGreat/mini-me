"""Pass 133 and pass 139: the mine lights and reads. The seam look, the lamp rule and the grade are here."""

from __future__ import annotations

import re
import unittest
from pathlib import Path

BETA = Path(__file__).resolve().parents[2] / "projects" / "hidden-gems-beta"
CAVERN = BETA / "src" / "server" / "VillageCavern.luau"
AIR = BETA / "src" / "server" / "MineAir.luau"
MINING = BETA / "src" / "server" / "PhysicalMining.luau"
GRID = BETA / "src" / "server" / "HoleGrid.luau"
CLIENT = BETA / "src" / "client" / "MineLifeClient.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MineLightTest(unittest.TestCase):
    def setUp(self) -> None:
        self.cavern = CAVERN.read_text()
        self.air = AIR.read_text()
        self.mining = MINING.read_text()

    def test_every_tier_row_carries_its_own_lamp_value(self) -> None:
        rows = re.findall(r'id = "(\w+)".*?glowBrightness = ([\d.]+)', self.cavern, re.S)
        values = dict(rows[:3])
        # Brightness pass 1: timber 1.1 -> 0.9, dark 1.5 -> 0.8, vault 1.5 -> 1.0.
        self.assertEqual(values.get("timber"), "0.9")
        self.assertEqual(values.get("dark"), "0.8")
        self.assertEqual(values.get("vault"), "1.0")
        self.assertNotIn("glowBrightness = 0.45", self.cavern)

    def test_the_dark_tier_has_one_lamp_rule_for_the_whole_cluster(self) -> None:
        # the lamp value is read from the tier row by lightSeams, never typed per lamp
        self.assertIn("lamp.Brightness = if m:GetAttribute(\"Spent\") then 0.2 else tier.glowBrightness", self.cavern)
        self.assertIn('byTier[tostring(m:GetAttribute("SeamTier"))] or Cavern.TIERS[1]', self.cavern)
        dark = self.cavern[self.cavern.index('id = "dark"'):]
        dark = dark[: dark.index("},")]
        self.assertEqual(dark.count("glowBrightness"), 1, "one number for the cluster, not one per lamp")
        self.assertIn("glowRange = 14", dark)
        # brightness pass 2: the dark-tier seam lamp is sage-grey so the walls read neutral, not green
        self.assertIn("seamColor = Color3.fromRGB(168, 178, 172)", dark)
        self.assertNotIn("Color3.fromRGB(138, 206, 120)", dark)

    def test_every_tier_closes_its_ceiling(self) -> None:
        # pass 139: two half slabs left an 8-stud slot and the sun lit the tunnel
        self.assertIn('part(model, "Ceiling", Vector3.new(w + 2.4, 3, length), CFrame.new(x, y + h, zc)', self.cavern)
        self.assertNotIn("w / 2 - 4, 3, length", self.cavern)

    def test_the_hole_grid_never_fills_a_tunnel(self) -> None:
        grid = GRID.read_text()
        self.assertIn("local function insideMine", grid)
        self.assertIn("not insideMine(at)", grid)
        self.assertNotIn('name = "shard"', grid)
        self.assertNotIn('name = "vault"', grid)

    def test_the_seam_has_a_pale_cut_face_and_glow_in_its_cracks(self) -> None:
        self.assertIn('"Cut face"', self.cavern)
        self.assertIn('"Crack glow"', self.cavern)
        self.assertIn("tier.seamColor:Lerp(Color3.fromRGB(72, 74, 80), 0.70)", self.cavern)
        self.assertIn('model:SetAttribute("FaceTint", pale)', self.cavern)
        self.assertIn('model:SetAttribute("BreakTint"', self.cavern)

    def test_every_seam_shows_one_line_with_its_grade(self) -> None:
        self.assertIn('tag.Name = "GradeTag"', self.cavern)
        self.assertIn('text.Name = "Grade"', self.cavern)
        self.assertIn("text.Text = Config.gradeNames[math.clamp(grade, 1, #Config.gradeNames)]", self.cavern)
        # the tag rides the core, so the numeral is also where the pick lands
        self.assertIn("tag.Parent = core", self.cavern)
        self.assertIn('model:SetAttribute("Grade", grade)', self.cavern)
        # one line, no word grades: nothing but the numeral is written
        self.assertNotIn("text.Text = tier.label", self.cavern)

    def test_the_grade_on_the_wall_is_the_grade_in_the_core(self) -> None:
        # Pass 149: the letter comes from Config, from the node's own numeral. The old helper is gone
        # on purpose - a missing `Mining.gradeName` stopped this block half way and left the core
        # wearing the random letter it was made with. These four lines fail if that path comes back.
        self.assertIn('local shown = seam:GetAttribute("Grade")', self.mining)
        self.assertIn("row.grade = math.clamp(math.floor(forcedGrade), 1, #Config.gradeNames)", self.mining)
        self.assertIn("row.gradeName = Config.gradeNames[row.grade]", self.mining)
        self.assertNotIn("row.gradeName = SharedMining.gradeName(", self.mining)
        self.assertLess(self.mining.index("row.gradeName = Config.gradeNames[row.grade]"),
                        self.mining.index('row.label = "Tier "'), "the letter must be set before the label")
        self.assertIn('core:SetAttribute("GradeName", row.gradeName)', self.mining)

    def test_one_lamp_rule_switches_any_extra_light_off(self) -> None:
        self.assertIn("function Cavern.lightSeams", self.cavern)
        self.assertIn("d.Enabled = false", self.cavern)
        self.assertIn("local lamps, extras = Cavern.lightSeams(holder)", self.cavern)
        # the lamp rides the core that already existed, so the rule makes no part
        self.assertIn('local lamp = core and core:FindFirstChild("Glow")', self.cavern)

    def test_the_buried_lantern_is_taken_out_not_switched_off(self) -> None:
        self.assertIn("function Cavern.clearBuriedLanterns", self.cavern)
        self.assertIn("host:Destroy()", self.cavern)
        self.assertIn("local buried = Cavern.clearBuriedLanterns()", self.cavern)
        self.assertNotIn("function Cavern.dimBuriedLanterns", self.cavern)

    def test_the_mine_air_is_one_pool_and_one_loop(self) -> None:
        self.assertEqual(self.air.count("RunService.Heartbeat:Connect"), 1)
        self.assertIn("local SLOTS = 4", self.air)
        self.assertIn("slot.emitter:Emit", self.air)
        self.assertIn("function MineAir.settle", self.air)
        self.assertIn("function MineAir.hum", self.air)
        self.assertIn("function MineAir.cost", self.air)

    def test_the_strike_uses_the_air_and_keeps_the_old_sound_as_a_fallback(self) -> None:
        self.assertIn("air.hit(face, tier,", self.mining)
        self.assertIn("air.settle(core.Position, rank)", self.mining)
        self.assertIn("air.hum(core, tier, rank)", self.mining)
        self.assertIn("\t\tsound(seam, face, tier)", self.mining)

    def test_dust_and_sound_ride_the_contact_frame_only(self) -> None:
        client = CLIENT.read_text()
        # the swing remote is fired from the pose clock's impact callback, not on the click
        self.assertIn("swingArm(function()", client)
        for gone in ("SwingTrail", "HG_TrailPool", "TOOL_TRAIL"):
            self.assertNotIn(gone, client, "removed swing trail is back: " + gone)
        self.assertIn("ev:FireServer(aim)", client)
        self.assertNotIn("ev:FireServer(aim)\n\ttask.delay", client)
        # and the server makes the dust and the sound in the same call as the hit
        self.assertIn('player:SetAttribute("Mine_HitWall", workspace:GetServerTimeNow())', self.mining)


if __name__ == "__main__":
    unittest.main()
