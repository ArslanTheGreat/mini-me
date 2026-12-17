"""Pass 4 round 17: ToolUse.onUse refuses a dead or missing Humanoid before cooldown or job."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass4Round17Test(unittest.TestCase):
    def test_tooluse_dead_humanoid_guard(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "ToolUse.luau").read_text(encoding="utf-8"))
        onuse = code[code.index("local function onUse(player, id)"):code.index("local started = false")]
        self.assertIn("local char = player.Character", onuse)
        self.assertIn('local hum = char and char:FindFirstChildOfClass("Humanoid")', onuse)
        self.assertIn('if char and (not hum or (type(hum.Health) == "number" and hum.Health <= 0)) then', onuse)
        self.assertIn("return", onuse)
        self.assertLess(onuse.index("if char and (not hum"), onuse.index('local gap = tonumber(tool:GetAttribute("Cooldown")) or 1'))
        self.assertLess(onuse.index("if char and (not hum"), onuse.index("if job(player, tool) then"))


if __name__ == "__main__":
    unittest.main()
