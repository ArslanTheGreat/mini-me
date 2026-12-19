"""Pass 3 round 3: late Impact events after death or respawn are ignored."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass3Round03Test(unittest.TestCase):
    def test_impact_ignores_dead_or_stale_character(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        impact = code[code.index("local function onImpact"):code.index("local function bindTool")]
        self.assertIn("local character = state.character", impact)
        self.assertIn('local humanoid = character and character:FindFirstChildOfClass("Humanoid")', impact)
        self.assertIn("if not character or player.Character ~= character or not humanoid or not liveHealth or liveHealth ~= liveHealth or liveHealth <= 0 or math.abs(liveHealth) == math.huge then", impact)
        self.assertLess(impact.index("player.Character ~= character"), impact.index("flash(at, colour)"))
        died = code[code.index("humanoid.Died:Connect"):code.index("character.ChildAdded:Connect")]
        self.assertIn("state.character = nil", died)


if __name__ == "__main__":
    unittest.main()
