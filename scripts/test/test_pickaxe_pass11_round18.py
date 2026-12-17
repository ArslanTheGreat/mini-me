"""Pass 11 round 18: ToolOwn.equipped skips retired tools in fallback."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass11Round18Test(unittest.TestCase):
    def test_equipped_skips_retired_tool_in_fallback(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/ToolOwn.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function ToolOwn.equipped(player, id)"):code.index("function ToolOwn.equip(player, id): string")]
        fallback = fn[fn.index("for _, child in ipairs(char:GetChildren()) do"):]
        self.assertIn('child:GetAttribute("ToolId") == id and not child.Name:find("_retired_")', fallback)


if __name__ == "__main__":
    unittest.main()
