"""Pass 5 round 13: PhysicalMining.strike ignores a non-RemoteEvent Impact child."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass5Round13Test(unittest.TestCase):
    def test_strike_guards_impact_remote(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "PhysicalMining.luau").read_text(encoding="utf-8"))
        self.assertIn('if fx and not fx:IsA("RemoteEvent") then', code)
        self.assertIn("fx = nil", code)
        self.assertIn("if fx and hasPickaxe then", code)
        self.assertLess(code.index('if fx and not fx:IsA("RemoteEvent") then'), code.index("if fx and hasPickaxe then"))


if __name__ == "__main__":
    unittest.main()
