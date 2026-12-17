"""Pass 15 round 16: MineLifeClient CharacterAdded skips a dead or invalid body before watchTools."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass15Round16Test(unittest.TestCase):
    def test_character_added_health_guard_before_watch(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/MineLifeClient.luau").read_text(encoding="utf-8"))
        added = code[code.index("player.CharacterAdded:Connect(function(char)"):code.index("player.CharacterRemoving:Connect(function()")]
        guard = 'if not hum or type(hum.Health) ~= "number" or hum.Health <= 0 or hum.Health ~= hum.Health or hum.Health == math.huge or hum.Health == -math.huge then'
        self.assertIn('local hum = char and char:FindFirstChildOfClass("Humanoid")', added)
        self.assertIn(guard, added)
        self.assertIn("return", added[added.index(guard):added.index("if player.Character ~= char then")])
        self.assertIn("if player.Character ~= char then\n\t\treturn\n\tend\n\twatchTools()", added)
        self.assertLess(added.index("task.wait(0.6)"), added.index(guard))
        self.assertLess(added.index(guard), added.index("if player.Character ~= char then"))
        self.assertLess(added.index("if player.Character ~= char then"), added.index("watchTools()"))


if __name__ == "__main__":
    unittest.main()
