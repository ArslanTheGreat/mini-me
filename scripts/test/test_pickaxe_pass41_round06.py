"""Pass 41 round 6: PhysicalMining.oreNodeNear non-Instance player returns nil"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass41Round06Test(unittest.TestCase):
    def test_round_06(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        fn = code[code.index('local function oreNodeNear(player: Player, dir: Vector3)'):code.index('function PhysicalMining.strike(player: Player, dir: Vector3?)')]
        for s in ['if typeof(player) ~= "Instance" then', 'return nil, nil', 'local ch = player.Character']:
            self.assertIn(s, fn)
        self.assertLess(fn.index('if typeof(player) ~= "Instance" then'), fn.index('local ch = player.Character'), "guard must come before the read")
        self.assertLess(fn.index('return nil, nil'), fn.index('local ch = player.Character'))

if __name__ == "__main__":
    unittest.main()
