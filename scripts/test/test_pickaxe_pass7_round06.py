"""Pass 7 round 6: ToolUse.onUse sanitizes a NaN or non-positive Cooldown."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass7Round06Test(unittest.TestCase):
    def test_on_use_sanitizes_cooldown(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "ToolUse.luau").read_text(encoding="utf-8"))
        onuse = code[code.index("local function onUse(player, id)"):code.index("local started = false")]
        self.assertIn('local gap = tonumber(tool:GetAttribute("Cooldown")) or 1', onuse)
        self.assertIn('if type(gap) ~= "number" or not (gap > 0) then', onuse)
        self.assertIn("gap = 1", onuse)
        self.assertLess(onuse.index('if type(gap) ~= "number" or not (gap > 0) then'), onuse.index('if now - (mine[id] or -1) < gap then'))


if __name__ == "__main__":
    unittest.main()
