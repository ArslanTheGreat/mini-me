"""Pass 41 round 5: PhysicalMining.nearestSeam non-Vector3 dir returns no aim"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass41Round05Test(unittest.TestCase):
    def test_round_05(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        fn = code[code.index('local function nearestSeam(player: Player, dir: Vector3)'):code.index('local function refuse(player: Player, why: string)')]
        for s in ['if typeof(dir) ~= "Vector3" then', 'return nil, 0, "no aim", nil', 'delta.Unit:Dot(dir)']:
            self.assertIn(s, fn)
        self.assertLess(fn.index('if typeof(dir) ~= "Vector3" then'), fn.index('delta.Unit:Dot(dir)'), "guard must come before the read")
        self.assertLess(fn.index('return nil, 0, "no aim", nil'), fn.index('delta.Unit:Dot(dir)'))

if __name__ == "__main__":
    unittest.main()
