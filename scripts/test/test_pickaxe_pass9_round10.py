"""Pass 9 round 10: the pop flash late hide skips a destroyed pooled part."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass9Round10Test(unittest.TestCase):
    def test_pop_flash_late_hide_guards_parent(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/MineLifeClient.luau").read_text(encoding="utf-8"))
        pop = code[code.index("local function popFlash(at, rank)"):code.index("local mineRemoteConnections = {}")]
        self.assertIn("task.delay(0.6, function()", pop)
        self.assertIn("if slot.token == token then", pop)
        self.assertIn("if flash and flash.Parent then", pop)
        self.assertLess(pop.index("if slot.token == token then"), pop.index("if flash and flash.Parent then"))
        self.assertLess(pop.index("if flash and flash.Parent then"), pop.index("flash.Transparency = 1"))


if __name__ == "__main__":
    unittest.main()
