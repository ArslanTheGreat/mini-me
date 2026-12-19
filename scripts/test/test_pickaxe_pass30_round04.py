"""Pass 30 round 04: ToolUse sack job sanitizes Haul."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass30Round04Test(unittest.TestCase):
    def test_round_04_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/ToolUse.luau").read_text(encoding="utf-8"))
        fn = code[code.index("sack = function(player, _tool)"):code.index("lantern = function(player, _tool)")]
        guard = 'if type(rawHaul) ~= "number" and type(rawHaul) ~= "string" then'
        self.assertIn("local rawHaul = player:GetAttribute(\"Haul\")", fn)
        self.assertIn(guard, fn)
        self.assertIn("local haul = tonumber(rawHaul)", fn)
        self.assertIn("player:SetAttribute(\"Haul\", haul + 1)", fn)
        self.assertLess(fn.index(guard), fn.index("local haul = tonumber(rawHaul)"))


if __name__ == "__main__":
    unittest.main()
