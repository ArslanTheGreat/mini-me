"""Pass 22 round 12: PickaxeJuiceClient.onImpact refuses a non-number or infinite Health body."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass22Round12Test(unittest.TestCase):
    def test_round_12(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        sl = code[code.index('local function onImpact(at, _tier, hitColour, breaking)'):code.index('if not state.tool then')]
        pos = 0
        at = sl.find('local liveHealth = humanoid and tonumber(humanoid.Health)', pos)
        self.assertNotEqual(-1, at, 'local liveHealth = humanoid and tonumber(humanoid.Health)')
        pos = at + 1
        at = sl.find('if not character or player.Character ~= character or not humanoid or not liveHealth or liveHealth ~= liveHealth or liveHealth <= 0 or math.abs(liveHealth) == math.huge then', pos)
        self.assertNotEqual(-1, at, 'if not character or player.Character ~= character or not humanoid or not liveHealth or liveHealth ~= liveHealth or liveHealth <= 0 or math.abs(liveHealth) == math.huge then')
        pos = at + 1
        at = sl.find('return', pos)
        self.assertNotEqual(-1, at, 'return')
        pos = at + 1

if __name__ == "__main__":
    unittest.main()
