"""Pass 33 round 1: PickaxeJuiceClient.releaseTool clears the impact dedupe memory.

New in pass 33: no earlier pickaxe pass reset lastImpactAt, lastImpactTier, lastImpactColour,
lastImpactClock or lastImpactBreaking when the tool is released, so the next life could drop
its first hit as a duplicate or break echo of the old one.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass33Round01Test(unittest.TestCase):
    def test_round_01_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function releaseTool()"):code.index("local function watchCharacter(character)")]
        anchor = "state.lastHitClock = nil"
        reset = "lastImpactAt, lastImpactTier, lastImpactColour, lastImpactClock = nil, nil, nil, nil"
        breaking = "lastImpactBreaking = nil"
        self.assertIn(anchor, fn)
        self.assertIn(reset, fn)
        self.assertIn(breaking, fn)
        self.assertLess(fn.index(anchor), fn.index(reset))
        self.assertLess(fn.index(anchor), fn.index(breaking))


if __name__ == "__main__":
    unittest.main()
