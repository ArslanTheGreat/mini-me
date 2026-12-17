"""Pass 6 round 18: ToolOwn.equip refuses overlapping Equip calls for one player."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass6Round18Test(unittest.TestCase):
    def test_equip_refuses_overlap(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "ToolOwn.luau").read_text(encoding="utf-8"))
        self.assertIn("local equipBusy = {}", code)
        equip = code[code.index("function ToolOwn.equip(player, id): string"):code.index("local started = false")]
        self.assertIn("if equipBusy[player] then", equip)
        self.assertIn('return "equip busy"', equip)
        self.assertIn("local ok, result = pcall(function()", equip)
        self.assertIn("equipBusy[player] = nil", equip)
        self.assertIn("equipBusy[leaving] = nil", code)


if __name__ == "__main__":
    unittest.main()
