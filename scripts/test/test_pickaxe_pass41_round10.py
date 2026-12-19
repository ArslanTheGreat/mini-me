"""Pass 41 round 10: PickaxeJuiceClient.coreNear non-Vector3 at returns nil"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass41Round10Test(unittest.TestCase):
    def test_round_10(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index('local function coreNear(at: Vector3)'):code.index('local function onCorePop(at, _rank)')]
        for s in ['if typeof(at) ~= "Vector3" then', 'return nil', '(inst.Position - at).Magnitude']:
            self.assertIn(s, fn)
        self.assertLess(fn.index('if typeof(at) ~= "Vector3" then'), fn.index('(inst.Position - at).Magnitude'), "guard must come before the read")
        self.assertLess(fn.index('return nil'), fn.index('(inst.Position - at).Magnitude'))

if __name__ == "__main__":
    unittest.main()
