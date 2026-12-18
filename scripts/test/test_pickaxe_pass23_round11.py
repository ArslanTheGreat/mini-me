"""Pass 23 round 11: MineLife Swing listener refuses a non-finite Health body."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass23Round11Test(unittest.TestCase):
    def test_round_11(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/MineLife.luau").read_text(encoding="utf-8"))
        start = code.index('swing.OnServerEvent:Connect(function(player, dir)')
        sl = code[start:code.index('local now = os.clock()', start)]
        pos = 0
        at = sl.find('if bodyHum and type(bodyHum.Health) == "number" and (not (bodyHum.Health > 0) or math.abs(bodyHum.Health) == math.huge) then', pos)
        self.assertNotEqual(-1, at, 'if bodyHum and type(bodyHum.Health) == "number" and (not (bodyHum.Health > 0) or math.abs(bodyHum.Health) == math.huge) then')
        pos = at + 1
        at = sl.find('print("[MineLife] dead body swing refused")', pos)
        self.assertNotEqual(-1, at, 'print("[MineLife] dead body swing refused")')
        pos = at + 1
        at = sl.find('return', pos)
        self.assertNotEqual(-1, at, 'return')
        pos = at + 1
        at = sl.find('if bodyHum and (bodyHum.Sit == true or bodyHum.PlatformStand == true) then', pos)
        self.assertNotEqual(-1, at, 'if bodyHum and (bodyHum.Sit == true or bodyHum.PlatformStand == true) then')
        pos = at + 1

if __name__ == "__main__":
    unittest.main()
