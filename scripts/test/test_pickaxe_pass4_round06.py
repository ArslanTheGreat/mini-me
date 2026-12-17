"""Pass 4 round 6: ToolOwn.sync only runs Pickaxe.fit for the pickaxe."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass4Round06Test(unittest.TestCase):
    def test_toolown_fit_only_pickaxe(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "ToolOwn.luau").read_text(encoding="utf-8"))
        sync = code[code.index("function ToolOwn.sync(player)"):code.index("function ToolOwn.equipped(player, id)")]
        self.assertIn('if id == "pickaxe" then\n\t\t\t\t\ttask.spawn(function()', sync)
        self.assertIn("pcall(Pickaxe.fit, fresh)", sync)
        self.assertLess(sync.index('if id == "pickaxe" then'), sync.index("pcall(Pickaxe.fit, fresh)"))


if __name__ == "__main__":
    unittest.main()
