"""Pass 10 round 19: ToolUse.onUse treats NaN health as dead and caps an infinite Cooldown."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass10Round19Test(unittest.TestCase):
    def test_tool_use_rejects_nan_health_and_infinite_cooldown(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/ToolUse.luau").read_text(encoding="utf-8"))
        onuse = code[code.index("local function onUse(player, id)"):code.index("local started = false")]
        old_health = 'if char and (not hum or (type(hum.Health) == "number" and hum.Health <= 0)) then'
        nan_health = 'if char and hum and type(hum.Health) == "number" and not (hum.Health > 0) then'
        self.assertIn(old_health, onuse)
        self.assertIn(nan_health, onuse)
        self.assertLess(onuse.index(old_health), onuse.index(nan_health))
        self.assertLess(onuse.index(nan_health), onuse.index('local gap = tonumber(tool:GetAttribute("Cooldown")) or 1'))
        self.assertIn('if type(gap) ~= "number" or not (gap > 0) then', onuse)
        self.assertIn("if gap == math.huge then", onuse)
        self.assertIn("gap = 1", onuse)
        self.assertLess(onuse.index("if type(gap) ~= \"number\" or not (gap > 0) then"), onuse.index("if gap == math.huge then"))
        self.assertLess(onuse.index("if gap == math.huge then"), onuse.index("local now = os.clock()"))


if __name__ == "__main__":
    unittest.main()
