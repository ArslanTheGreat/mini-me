"""Pickaxe feel pass 90 round 03: carry step uses shared swing stage reader (TEST ONLY)."""
from __future__ import annotations
import hashlib, re, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
SERVER = BETA / "server/PhysicalMining.luau"
PICK = BETA / "shared/Pickaxe.luau"
TOOLS = BETA / "client/Tools.luau"
def raw(path: Path) -> str:
    return path.read_text(encoding="utf-8")
def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in raw(path).splitlines())
def parity(t):
    for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau"), (SERVER, MAP/"Server/PhysicalMining.luau")):
        t.assertEqual(a.read_bytes(), b.read_bytes(), a.name)
def fn(c, start, end):
    return c[c.index(start):c.index(end)]
def fn_next(c, start):
    i = c.index(start)
    j = c.find(chr(10) + "local function ", i + 1)
    return c[i:j if j != -1 else len(c)]
class Pass90Round03(unittest.TestCase):
    def test_round_03(self):
        c = code(CARRY)
        step = c[c.index('function PickaxeCarry.step('):]
        step = step[:step.index("\nfunction ", 1)]
        old = 'local rawStage = character:GetAttribute("HG_ComboStage") or character:GetAttribute("HG_SwingStage") or 1'
        self.assertIn(old, step)
        self.assertIn('rawStage = PickaxeCarry.swingStageFor(character, rawStage)', step)
        self.assertLess(step.index(old), step.index('rawStage = PickaxeCarry.swingStageFor(character, rawStage)'))
        self.assertLess(step.index('rawStage = PickaxeCarry.swingStageFor(character, rawStage)'), step.index('PickaxeCarry.rhythmFor(rawStage)'))
if __name__ == "__main__":
    unittest.main()
