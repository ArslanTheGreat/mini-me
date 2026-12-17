"""Pass 7 round 4: ToolOwn.sync skips a build when the Backpack is missing."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass7Round04Test(unittest.TestCase):
    def test_sync_requires_backpack(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "ToolOwn.luau").read_text(encoding="utf-8"))
        sync = code[code.index("function ToolOwn.sync(player)"):code.index("function ToolOwn.equipped(player, id)")]
        self.assertIn('local bag = player:FindFirstChildOfClass("Backpack")', sync)
        self.assertIn("if not bag then", sync)
        self.assertIn('table.insert(lines, string.format("%s(NO_BACKPACK)", id))', sync)
        self.assertIn("fresh.Parent = bag", sync)
        self.assertNotIn('fresh.Parent = player:FindFirstChildOfClass("Backpack") or player', sync)
        self.assertLess(sync.index("if not bag then"), sync.index("local fresh = Tools.build(id, tier)"))


if __name__ == "__main__":
    unittest.main()
