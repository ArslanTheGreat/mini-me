"""Pass 4 round 16: PhysicalMining.start is idempotent."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass4Round16Test(unittest.TestCase):
    def test_physical_start_once(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "PhysicalMining.luau").read_text(encoding="utf-8"))
        self.assertIn("local started = false", code)
        start = code[code.index("function PhysicalMining.start()"):]
        self.assertIn("if started then", start)
        self.assertIn('return "PhysicalMining already started"', start)
        self.assertIn("started = true", start)
        self.assertLess(start.index("if started then"), start.index("ensurePool()"))
        self.assertLess(start.index("started = true"), start.index("ensurePool()"))
        self.assertIn("ensureStarterRock()", start)


if __name__ == "__main__":
    unittest.main()
