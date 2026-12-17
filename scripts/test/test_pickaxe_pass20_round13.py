"""Pass 20 round 13: PickaxeClient CharacterAdded ignores a removed body after the settle wait."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass20Round13Test(unittest.TestCase):
    def test_character_added_checks_body_parent(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeClient.luau").read_text(encoding="utf-8"))
        added = code[code.index("player.CharacterAdded:Connect(function(char)"):code.index("player.CharacterRemoving:Connect(function()")]
        guard = "if not char.Parent then"
        hum = 'local hum = char:FindFirstChildOfClass("Humanoid")'
        self.assertIn(guard, added)
        self.assertIn(hum, added)
        self.assertLess(added.index("task.wait(0.6)"), added.index(guard))
        self.assertLess(added.index(guard), added.index(hum))
        block = added[added.index(guard):added.index(hum)]
        self.assertIn("return", block)


if __name__ == "__main__":
    unittest.main()
