"""Pass 22 round 15: PickaxeJuiceClient.onImpact sanitizes a non-finite hit colour."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass22Round15Test(unittest.TestCase):
    def test_round_15(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        sl = code[code.index('local function onImpact(at, _tier, hitColour, breaking)'):code.index('local chipsOk, chipsErr = pcall(chips, at, colour)')]
        pos = 0
        at = sl.find('local colour = profileNow().glow', pos)
        self.assertNotEqual(-1, at, 'local colour = profileNow().glow')
        pos = at + 1
        at = sl.find('if typeof(hitColour) == "Color3" and hitColour.R == hitColour.R', pos)
        self.assertNotEqual(-1, at, 'if typeof(hitColour) == "Color3" and hitColour.R == hitColour.R')
        pos = at + 1
        at = sl.find('math.abs(hitColour.B) ~= math.huge then', pos)
        self.assertNotEqual(-1, at, 'math.abs(hitColour.B) ~= math.huge then')
        pos = at + 1
        at = sl.find('colour = hitColour', pos)
        self.assertNotEqual(-1, at, 'colour = hitColour')
        pos = at + 1
        at = sl.find('flash(at, colour)', pos)
        self.assertNotEqual(-1, at, 'flash(at, colour)')
        pos = at + 1

if __name__ == "__main__":
    unittest.main()
