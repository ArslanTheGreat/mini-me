"""Pass 34 round 19: PickaxeClient CharacterAdded refuses a non-Instance character after the wait"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass34Round19Test(unittest.TestCase):
    def test_round_19_character_added_character(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeClient.luau").read_text(encoding="utf-8"))
        added = code[code.index("player.CharacterAdded:Connect(function(char)"):code.index("player.CharacterRemoving:Connect(function()")]
        guard = 'if typeof(char) ~= "Instance" then'
        self.assertIn(guard, added)
        self.assertLess(added.index("task.wait(0.6)"), added.index(guard))
        self.assertLess(added.index(guard), added.index("if not char.Parent then"))
        block = added[added.index(guard):added.index("if not char.Parent then")]
        self.assertIn("return", block)


if __name__ == "__main__":
    unittest.main()
