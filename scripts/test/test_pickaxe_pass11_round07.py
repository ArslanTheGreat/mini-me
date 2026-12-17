"""Pass 11 round 7: PickaxeSwing.playR6 rejects an infinite combo stage."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass11Round07Test(unittest.TestCase):
    def test_play_r6_rejects_infinite_combo_stage(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeSwing.luau").read_text(encoding="utf-8"))
        play = code[code.index("function PickaxeSwing.playR6(character, kind, onImpact)"):code.index("function PickaxeSwing.play(character, kind, onImpact)")]
        self.assertIn("if requestedStage == math.huge or requestedStage == -math.huge or requestedStage ~= requestedStage then", play)
        self.assertIn("stage = 1", play)
        self.assertLess(play.index("if requestedStage == math.huge or requestedStage == -math.huge or requestedStage ~= requestedStage then"), play.index("local strike = PickaxeClip.strike(stage)"))


if __name__ == "__main__":
    unittest.main()
