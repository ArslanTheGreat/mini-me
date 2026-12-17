"""Pass 5 round 3: MineLife.start checks nodes before it sets started."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass5Round03Test(unittest.TestCase):
    def test_start_requires_nodes_before_guard(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "MineLife.luau").read_text(encoding="utf-8"))
        start = code[code.index("function MineLife.start(Cavern, nodes)"):code.index("local function watchPlayer")]
        self.assertIn("if not nodes then", start)
        self.assertIn('return "MineLife needs nodes"', start)
        self.assertLess(start.index("if not nodes then"), start.index("started = true"))
        self.assertNotIn("if not nodes then return end", start)


if __name__ == "__main__":
    unittest.main()
