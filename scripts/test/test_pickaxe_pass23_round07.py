"""Pass 23 round 7: PickaxeSwing.playR6 refuses a non-number raw Health."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass23Round07Test(unittest.TestCase):
    def test_round_07(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeSwing.luau").read_text(encoding="utf-8"))
        sl = code[code.index('function PickaxeSwing.playR6(character, kind, onImpact)'):code.index('local humHealth = hum and tonumber(hum.Health)')]
        pos = 0
        at = sl.find('if hum and type(hum.Health) ~= "number" then', pos)
        self.assertNotEqual(-1, at, 'if hum and type(hum.Health) ~= "number" then')
        pos = at + 1
        at = sl.find('print("[Swing] no living Humanoid: no swing")', pos)
        self.assertNotEqual(-1, at, 'print("[Swing] no living Humanoid: no swing")')
        pos = at + 1
        at = sl.find('return 0', pos)
        self.assertNotEqual(-1, at, 'return 0')
        pos = at + 1

if __name__ == "__main__":
    unittest.main()
