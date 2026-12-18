"""Pass 43 round 5: PickaxeJuiceClient.sparks refuses a non-Instance state character.

New in pass 43: a fresh guard in the pickaxe, mining or tool lane.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass43Round05Test(unittest.TestCase):
    def test_round_05_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index('local function sparks(at: Vector3, colour: Color3)'):code.index('local function impactFrameFlash()')]
        lines = [
        'local stageChar = state.character',
        'if stageChar ~= nil and typeof(stageChar) ~= "Instance" then',
        'stageChar = nil',
        'local rawStage = stageChar and (stageChar:GetAttribute("HG_ImpactStage") or stageChar:GetAttribute("HG_ComboStage")) or 1',
        ]
        for line in lines:
            self.assertIn(line, fn)
        for earlier, later in zip(lines, lines[1:]):
            self.assertLess(fn.index(earlier), fn.index(later), earlier)


if __name__ == "__main__":
    unittest.main()
