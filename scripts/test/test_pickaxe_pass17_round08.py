"""Pass 17 round 8: ToolUse.onUse refuses a non-number or infinite Health body."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass17Round08Test(unittest.TestCase):
    def test_on_use_refuses_invalid_health(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/ToolUse.luau").read_text(encoding="utf-8"))
        onuse = code[code.index("local function onUse(player, id)"):code.index("local started = false")]
        nan_health = 'if char and hum and type(hum.Health) == "number" and not (hum.Health > 0) then'
        guard = 'if char and hum and (type(hum.Health) ~= "number" or hum.Health == math.huge or hum.Health == -math.huge) then'
        gap_line = 'local gap = tonumber(tool:GetAttribute("Cooldown")) or 1'
        self.assertIn(nan_health, onuse)
        self.assertIn(guard, onuse)
        self.assertLess(onuse.index(nan_health), onuse.index(guard))
        self.assertLess(onuse.index(guard), onuse.index(gap_line))
        block = onuse[onuse.index(guard):onuse.index(gap_line)]
        self.assertIn("return", block)
        self.assertIn("has no living Humanoid, %s refused", block)


if __name__ == "__main__":
    unittest.main()
