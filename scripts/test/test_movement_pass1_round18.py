"""Movement audit pass 1 round 18: MoveFeel drops the arm overlay on death and a new character.

Test only; no Studio Play claim.
"""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FEEL = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "MoveFeel.luau"


def strip_comments(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class MovementPass1Round18Test(unittest.TestCase):
    def test_arm_overlay_stops_on_death_and_character_swap(self) -> None:
        code = strip_comments(FEEL.read_text(encoding="utf-8"))
        arm = code[code.index("local function armFrame"):code.index("RunService:BindToRenderStep")]
        self.assertIn("if humanoid.Health <= 0 then", arm)
        self.assertIn("forgetCharacter()", arm)
        added = code[code.index("player.CharacterAdded:Connect(function(character)"):code.index("player.CharacterRemoving:Connect")]
        self.assertIn("forgetCharacter()", added)
        self.assertIn("clear(character)", added)


if __name__ == "__main__":
    unittest.main()
