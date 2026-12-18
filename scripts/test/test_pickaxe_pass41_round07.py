"""Pass 41 round 7: PickaxeJuiceClient.rememberCore non-Instance instance is ignored"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass41Round07Test(unittest.TestCase):
    def test_round_07(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index('local function rememberCore(inst)'):code.index('for _, inst in ipairs(CollectionService:GetTagged("GemCore"))')]
        for s in ['if typeof(inst) ~= "Instance" then', 'return', 'inst:IsA("BasePart")']:
            self.assertIn(s, fn)
        self.assertLess(fn.index('if typeof(inst) ~= "Instance" then'), fn.index('inst:IsA("BasePart")'), "guard must come before the read")
        self.assertLess(fn.index('return'), fn.index('inst:IsA("BasePart")'))

if __name__ == "__main__":
    unittest.main()
