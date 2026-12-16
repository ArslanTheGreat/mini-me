"""Map-wide pass 2 round 20: a new SeamRush heavy core banks the old carried core first."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "SeamRush.luau"


class Part:
    def __init__(self, parent="character"):
        self.Parent = parent
        self.destroyed = False

    def Destroy(self):
        self.Parent = None
        self.destroyed = True


class MapPass2Round20(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.code = "\n".join(line.split("--", 1)[0] for line in self.raw.splitlines())
        self.give = self.code[self.code.index("local function giveHeavyCore(player: Player, tierId: string)"):self.code.index("bankCore = function(player: Player)")]

    def test_giveHeavyCore_banks_an_existing_carry_before_capture(self) -> None:
        self.assertIn("local bankCore: (Player) -> ()", self.code)
        self.assertIn("bankCore = function(player: Player)", self.code)
        before_part = self.give.index("if carrier[player] then")
        bank_call = self.give.index("bankCore(player)", before_part)
        part_new = self.give.index('local part = Instance.new("Part")')
        base_line = self.give.index("local base = if humanoid.WalkSpeed > 1 then humanoid.WalkSpeed else 18")
        self.assertLess(bank_call, part_new, "old carry must be banked before the new part is made")
        self.assertLess(bank_call, base_line, "old carry must be banked before base speed is read")
        self.assertIn("humanoid.WalkSpeed = held.speed", self.code)

    def test_second_core_banks_old_and_does_not_stack_the_slow(self) -> None:
        humanoid = {"WalkSpeed": 14.4}
        carrier = {"owner": {"part": Part(), "speed": 18.0, "applied": 14.4, "character": "ch", "tier": "timber"}}
        banked = []
        published = []

        def bank():
            held = carrier.pop("owner", None)
            if not held:
                return
            part = held["part"]
            if part and part.Parent:
                part.Destroy()
            if abs(humanoid["WalkSpeed"] - held["applied"]) <= 0.05:
                humanoid["WalkSpeed"] = held["speed"]
            published.append(False)
            banked.append(held["tier"])

        old_part = carrier["owner"]["part"]
        if carrier.get("owner"):
            bank()
        new_part = Part()
        base = humanoid["WalkSpeed"] if humanoid["WalkSpeed"] > 1 else 18
        applied = base * 0.8
        carrier["owner"] = {"part": new_part, "speed": base, "applied": applied, "character": "ch", "tier": "dark"}
        humanoid["WalkSpeed"] = applied

        self.assertEqual(["timber"], banked)
        self.assertTrue(old_part.destroyed)
        self.assertEqual(18.0, carrier["owner"]["speed"])
        self.assertEqual(14.4, humanoid["WalkSpeed"], "second carry is 80% of the restored base, not 80% of 14.4")
        self.assertEqual("dark", carrier["owner"]["tier"])
        self.assertIsNotNone(new_part.Parent)

    def test_stale_carry_is_cleared_without_reward_then_new_core_fits(self) -> None:
        humanoid = {"WalkSpeed": 18.0}
        old_part = Part("old_character")
        carrier = {"owner": {"part": old_part, "speed": 18.0, "applied": 14.4, "character": "old_character", "tier": "vault"}}
        banked = []
        ch = "new_character"

        def bank():
            held = carrier.pop("owner", None)
            if not held:
                return
            if held["character"] != ch or not held["part"] or not held["part"].Parent:
                if held["part"] and held["part"].Parent:
                    held["part"].Destroy()
                return
            banked.append(held["tier"])

        if carrier.get("owner"):
            bank()
        self.assertTrue(old_part.destroyed)
        self.assertEqual([], banked, "stale carry from an old body is not banked")
        self.assertNotIn("owner", carrier)
        new_part = Part()
        base = humanoid["WalkSpeed"] if humanoid["WalkSpeed"] > 1 else 18
        carrier["owner"] = {"part": new_part, "speed": base, "applied": base * 0.8, "character": ch, "tier": "timber"}
        self.assertEqual(18.0, carrier["owner"]["speed"])
        self.assertEqual(14.4, humanoid["WalkSpeed"] * 0.8)


if __name__ == "__main__":
    unittest.main()
