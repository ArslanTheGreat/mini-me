"""Pass 7 round 14: PickaxeClient delayed CharacterAdded ignores a dead body."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass7Round14Test(unittest.TestCase):
    def test_character_added_skips_dead_body(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "PickaxeClient.luau").read_text(encoding="utf-8"))
        added = code[code.index("player.CharacterAdded:Connect(function(char)"):code.index("player.CharacterRemoving:Connect(function()")]
        self.assertIn('local hum = char:FindFirstChildOfClass("Humanoid")', added)
        self.assertIn('if not hum or (type(hum.Health) == "number" and hum.Health <= 0) then', added)
        self.assertLess(added.index("task.wait(0.6)"), added.index("if not hum or"))
        self.assertLess(added.index("if not hum or"), added.index("watch(char)"))


if __name__ == "__main__":
    unittest.main()
