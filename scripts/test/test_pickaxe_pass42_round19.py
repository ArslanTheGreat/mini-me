"""Pass 42 round 19: OreNodes.dress refuses a non-table Config.economy"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass42Round19Test(unittest.TestCase):
    def test_round_19(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/OreNodes.luau").read_text(encoding="utf-8"))
        fn = code[code.index('function OreNodes.dress(node: any, index: number): string'):code.index('function OreNodes.start(root: any)')]
        guards = ['if Config.economy ~= nil and type(Config.economy) ~= "table" then', 'Config.economy = nil', 'local grades = Config.economy and Config.economy.pickByGrade']
        for g in guards:
            self.assertIn(g, fn)
        checks = [('if Config.economy ~= nil and type(Config.economy) ~= "table" then', 'Config.economy = nil'), ('Config.economy = nil', 'local grades = Config.economy and Config.economy.pickByGrade')]
        for a, b in checks:
            self.assertLess(fn.index(a), fn.index(b), "guard must come before the read")


if __name__ == "__main__":
    unittest.main()
