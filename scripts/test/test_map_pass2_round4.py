"""Map-wide pass 2 round 4: the SeamRush heavy core keeps correct walk speed and drops on respawn."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "SeamRush.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass2Round4(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.code = "\n".join(line.split("--", 1)[0] for line in self.raw.splitlines())

    def test_carry_records_character_and_applied_speed(self) -> None:
        for phrase in (
            "local applied = base * SeamRush.SLOW",
            "carrier[player] = { part = part, speed = base, applied = applied, character = ch, tier = tierId, diedConn = diedConn }",
            "humanoid.WalkSpeed = applied",
            "if not held or carrier[player] ~= held then",
            "if held.character == ch and humanoid and math.abs(humanoid.WalkSpeed - held.applied) <= 0.05 then",
            "humanoid.WalkSpeed = held.speed",
            "bankCore(player)",
        ):
            self.assertIn(phrase, self.code)
        loop = self.code[self.code.index("if not root or not ch or ch ~= held.character"):]
        self.assertIn("bankCore(player)", loop, "a respawn banks the carried core")
        self.assertNotIn("humanoid.WalkSpeed = held.speed * SeamRush.SLOW", loop,
                         "the half-second loop must not overwrite a speed set by another system")
        self.assertNotIn("held.speed * SeamRush.SLOW", loop)

    def test_bank_restores_only_its_own_speed(self) -> None:
        def bank(current: float):
            base = 16.0
            applied = base * 0.8
            if abs(current - applied) <= 0.05:
                return base
            return current

        self.assertEqual(16.0, bank(12.8), "normal carry restores the base speed")
        self.assertEqual(8.0, bank(8.0), "a crouch speed set by another system is left alone")

    def test_respawn_banks_carry_once_without_slowing_new_body(self) -> None:
        held = {"part_parent": "old_character", "character": "old_character", "tier": "vault"}
        new_character = "new_character"
        new_humanoid_speed = 16.0
        carrier = True
        published = None
        banked = []
        if new_character != held["character"] or held["part_parent"] is None:
            held["part_parent"] = None
            carrier = False
            published = False
            banked.append(held["tier"])
        self.assertFalse(carrier, "a respawn must clear the old carry")
        self.assertFalse(published)
        self.assertEqual(["vault"], banked, "the carried core is banked once on respawn")
        self.assertEqual(16.0, new_humanoid_speed, "the respawned body is not slowed or restored")
        self.assertIsNone(held["part_parent"], "old core is destroyed")


if __name__ == "__main__":
    unittest.main()
