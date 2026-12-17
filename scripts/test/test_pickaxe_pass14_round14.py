"""Pass 14 round 14: PickaxeSwing.playR6 retries a failed render bind."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass14Round14Test(unittest.TestCase):
    def test_play_r6_bind_failure_resets_writer_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeSwing.luau").read_text(encoding="utf-8"))
        play = code[code.index("function PickaxeSwing.playR6(character, kind, onImpact)"):code.index("function PickaxeSwing.play(character, kind, onImpact)")]
        self.assertIn("local ok = pcall(function()", play)
        self.assertIn("RunService:BindToRenderStep(PickaxeSwing.RENDER_NAME, PickaxeSwing.RENDER_PRIORITY, function()", play)
        self.assertIn("if not ok then", play)
        self.assertLess(play.index("local ok = pcall(function()"), play.index("if not ok then"))
        self.assertIn("writerBound = false", play[play.index("if not ok then"):])


if __name__ == "__main__":
    unittest.main()
