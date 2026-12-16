"""Pass 1 round 9: PickaxeClient delayed CharacterAdded ignores a stale character."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PICK = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "PickaxeClient.luau"


def strip_comments(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass1Round09Test(unittest.TestCase):
    def test_character_added_guard_after_wait(self) -> None:
        code = strip_comments(PICK.read_text(encoding="utf-8"))
        added = code[code.index("player.CharacterAdded:Connect(function(char)"):code.index('player:GetAttributeChangedSignal("BETA_Pick")')]
        self.assertIn("if player.Character ~= char then", added)
        self.assertLess(added.index("if player.Character ~= char then"), added.index("watch(char)"))
        self.assertLess(added.index("task.wait(0.6)"), added.index("if player.Character ~= char then"))


if __name__ == "__main__":
    unittest.main()
