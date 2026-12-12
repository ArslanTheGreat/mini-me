"""Pass 133: the mine lights and reads. The seam look and the one-lamp rule are checked here."""

from __future__ import annotations

import re
import unittest
from pathlib import Path

BETA = Path(__file__).resolve().parents[2] / "projects" / "hidden-gems-beta"
CAVERN = BETA / "src" / "server" / "VillageCavern.luau"
AIR = BETA / "src" / "server" / "MineAir.luau"
MINING = BETA / "src" / "server" / "PhysicalMining.luau"


class MineLightTest(unittest.TestCase):
    def setUp(self) -> None:
        self.cavern = CAVERN.read_text()
        self.air = AIR.read_text()
        self.mining = MINING.read_text()

    def test_every_tier_row_carries_its_own_lamp_value(self) -> None:
        rows = re.findall(r"id = \"(\w+)\".*?glowBrightness = ([\d.]+)", self.cavern, re.S)
        values = dict(rows[:3])
        self.assertEqual(values.get("timber"), "2.2")
        self.assertEqual(values.get("dark"), "3.0")
        self.assertEqual(values.get("vault"), "2.6")
        self.assertNotIn("glowBrightness = 0.45", self.cavern)

    def test_the_seam_has_a_pale_cut_face_and_glow_in_its_cracks(self) -> None:
        self.assertIn('"Cut face"', self.cavern)
        self.assertIn('"Crack glow"', self.cavern)
        self.assertIn("tier.seamColor:Lerp(Color3.fromRGB(255, 255, 255), 0.62)", self.cavern)
        self.assertIn('model:SetAttribute("FaceTint", pale)', self.cavern)
        self.assertIn('model:SetAttribute("BreakTint"', self.cavern)

    def test_the_break_face_takes_the_tier_tint(self) -> None:
        self.assertIn('face.Color = if spent then (model:GetAttribute("BreakTint")', self.cavern)
        self.assertIn('seam:GetAttribute("BreakTint")', self.mining)
        self.assertIn("local chunkColour = if typeof(breakTint)", self.mining)

    def test_one_lamp_rule_switches_any_extra_light_off(self) -> None:
        self.assertIn("function Cavern.lightSeams", self.cavern)
        self.assertIn("d.Enabled = false", self.cavern)
        self.assertIn("local lamps, extras = Cavern.lightSeams(holder)", self.cavern)
        # the lamp rides the core that already existed, so the rule makes no part
        self.assertIn('local lamp = core and core:FindFirstChild("Glow")', self.cavern)

    def test_the_buried_lantern_is_switched_off(self) -> None:
        self.assertIn("function Cavern.dimBuriedLanterns", self.cavern)
        self.assertIn("d.Enabled = false\n\t\t\t\t\td.Brightness = 0", self.cavern)

    def test_the_mine_air_is_one_pool_and_one_loop(self) -> None:
        self.assertEqual(self.air.count("RunService.Heartbeat:Connect"), 1)
        self.assertIn("local SLOTS = 4", self.air)
        self.assertIn("Workspace", self.air.replace("workspace", "Workspace"))
        # nothing is made per hit: the pool is built once, in make()
        self.assertEqual(self.air.count("Instance.new(\"Part\")"), 1)
        self.assertIn("slot.emitter:Emit", self.air)
        self.assertIn("function MineAir.settle", self.air)
        self.assertIn("function MineAir.hum", self.air)
        self.assertIn("function MineAir.cost", self.air)

    def test_the_strike_uses_the_air_and_keeps_the_old_sound_as_a_fallback(self) -> None:
        self.assertIn("air.hit(face, tier,", self.mining)
        self.assertIn("air.settle(core.Position, rank)", self.mining)
        self.assertIn("air.hum(core, tier, rank)", self.mining)
        self.assertIn("\t\tsound(seam, face, tier)", self.mining)


if __name__ == "__main__":
    unittest.main()
