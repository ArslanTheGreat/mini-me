"""Pass 36 round 11: PhysicalMining.ensureStarterRock refuses malformed tutorial config"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass36Round11Test(unittest.TestCase):
    def test_round_11_starter_regrow(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function ensureStarterRock(): boolean"):code.index("PhysicalMining.ensureStarterRock = ensureStarterRock")]
        a = 'if Config.nodes ~= nil and type(Config.nodes) ~= "table" then'
        b = 'if Config.nodes and Config.nodes.tutorial ~= nil and type(Config.nodes.tutorial) ~= "table" then'
        c = 'if Config.nodes and Config.nodes.tutorial and type(Config.nodes.tutorial.regrow) ~= "number" and type(Config.nodes.tutorial.regrow) ~= "string" then'
        read = "local configured = tonumber(Config.nodes and Config.nodes.tutorial and Config.nodes.tutorial.regrow)"
        for g in (a, b, c):
            self.assertIn(g, fn)
            self.assertLess(fn.index(g), fn.index(read))
        self.assertIn("Config.nodes = nil", fn)
        self.assertIn("Config.nodes.tutorial = nil", fn)
        self.assertIn("Config.nodes.tutorial.regrow = nil", fn)


if __name__ == "__main__":
    unittest.main()
