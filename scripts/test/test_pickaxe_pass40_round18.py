"""Pass 40 round 18: PickaxeJuiceClient.impactFrameFlash refuses a non-Instance state character.

New in pass 40: pass 33 round 5 guarded the raw stage attribute; impactFrameFlash still called GetAttribute on a non-Instance state.character.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass40Round18Test(unittest.TestCase):
    def test_round_18_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index('local function impactFrameFlash()'):code.index('local function shake(heavy: boolean)')]
        self.assertIn('if state.character ~= nil and typeof(state.character) ~= "Instance" then', fn)
        self.assertIn('state.character = nil', fn)
        self.assertIn('local stage = swingStageNow(state.character, 1)', fn)
        self.assertLess(fn.index('if state.character ~= nil and typeof(state.character) ~= "Instance" then'), fn.index('state.character = nil'))
        self.assertLess(fn.index('state.character = nil'), fn.index('local stage = swingStageNow(state.character, 1)'))


if __name__ == "__main__":
    unittest.main()
