"""Pass 36 round 12: PhysicalMining.popCore refuses a non-table Config.nodes"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass36Round12Test(unittest.TestCase):
    def test_round_12_pop_core_nodes(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function popCore"):code.index("function PhysicalMining.looseCore")]
        guard = 'if Config.nodes ~= nil and type(Config.nodes) ~= "table" then'
        read = "local def = kind and Config.nodes and Config.nodes[kind] or nil"
        self.assertIn(guard, fn)
        self.assertIn("Config.nodes = nil", fn[fn.index(guard):])
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
