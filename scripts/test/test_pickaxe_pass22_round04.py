"""Pass 22 round 4: PickaxeSwing.playR6 falls back from a non-string kind."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass22Round04Test(unittest.TestCase):
    def test_round_04(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeSwing.luau").read_text(encoding="utf-8"))
        sl = code[code.index('function PickaxeSwing.playR6(character, kind, onImpact)'):code.index('character:SetAttribute("HG_SwingSource"')]
        pos = 0
        at = sl.find('local swingKind = if type(kind) == "string" and kind ~= "" then kind else "swing"', pos)
        self.assertNotEqual(-1, at, 'local swingKind = if type(kind) == "string" and kind ~= "" then kind else "swing"')
        pos = at + 1
        at = sl.find('kind = swingKind,', pos)
        self.assertNotEqual(-1, at, 'kind = swingKind,')
        pos = at + 1

if __name__ == "__main__":
    unittest.main()
