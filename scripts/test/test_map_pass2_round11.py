"""Map-wide pass 2 round 11: Hoverboard welds every part to the deck and restores jump settings."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "Hoverboard.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass2Round11(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.build = self.raw[self.raw.index("local function build(cf)"):self.raw.index("function Board.has(player)")]
        self.equip = self.raw[self.raw.index("function Board.equip(player)"):self.raw.index("function Board.unequip(player)")]
        self.unequip = self.raw[self.raw.index("function Board.unequip(player)"):self.raw.index("function Board.toggle(player)")]

    def test_every_part_is_welded_to_the_deck(self) -> None:
        self.assertIn('local hold = Instance.new("WeldConstraint")', self.build)
        self.assertIn("hold.Part0 = deck", self.build)
        self.assertIn("hold.Part1 = d", self.build)
        self.assertIn("hold.Parent = d", self.build)
        self.assertIn("if d ~= deck then", self.build)

    def test_only_the_deck_is_welded_to_the_player_elsewhere(self) -> None:
        self.assertEqual(1, self.raw.count("weld.Part0 = hr"))
        self.assertEqual(1, self.raw.count("weld.Part1 = deck"))
        self.assertIn("weld.Parent = deck", self.equip)

    def test_jump_power_settings_are_saved_and_restored(self) -> None:
        for phrase in (
            "base = baseWalk,",
            "useJumpPower = hum.UseJumpPower,",
            "jumpPower = jumpPower,",
        ):
            self.assertIn(phrase, self.equip)
        for phrase in (
            "hum.WalkSpeed = finitePositive(r.base, finitePositive(Config.walkSpeed, 18))",
            "hum.UseJumpPower = r.useJumpPower",
            "hum.JumpPower = finitePositive(r.jumpPower, 50)",
        ):
            self.assertIn(phrase, self.unequip)

        hum = {"WalkSpeed": 16.0, "UseJumpPower": False, "JumpPower": 50.0}
        saved = {"base": hum["WalkSpeed"], "useJumpPower": hum["UseJumpPower"], "jumpPower": hum["JumpPower"]}
        hum["WalkSpeed"], hum["UseJumpPower"], hum["JumpPower"] = 34.0, True, 46.0
        self.assertEqual((34.0, True, 46.0), (hum["WalkSpeed"], hum["UseJumpPower"], hum["JumpPower"]))
        hum["WalkSpeed"] = saved["base"] or 18
        hum["UseJumpPower"] = saved["useJumpPower"]
        hum["JumpPower"] = saved["jumpPower"]
        self.assertEqual((16.0, False, 50.0), (hum["WalkSpeed"], hum["UseJumpPower"], hum["JumpPower"]))


if __name__ == "__main__":
    unittest.main()
