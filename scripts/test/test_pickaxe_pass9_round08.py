"""Pass 9 round 8: a lag frame that jumps over contact shows the contact pose before follow-through."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass9Round08Test(unittest.TestCase):
    def test_lag_frame_shows_contact_pose(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeSwing.luau").read_text(encoding="utf-8"))
        loop = code[code.index("RunService.PreSimulation:Connect(function(dt)"):code.index("function PickaxeSwing.stop(character)")]
        guard = "if not state.fired and state.elapsed >= contactAt - PickaxeSwing.CLOCK_EPS"
        self.assertIn("local contactAt = state.contactTime or PickaxeClip.CONTACT_TIME", loop)
        self.assertIn(guard, loop)
        self.assertIn("and state.elapsed - contactAt > 1 / PickaxeClip.FPS then", loop)
        self.assertIn("state.elapsed = contactAt", loop)
        self.assertIn("local pose = PickaxeClip.sampleStrikeR6(state.swingStage or 1, state.elapsed)", loop)
        self.assertLess(loop.index("state.elapsed = hold"), loop.index("local contactAt = state.contactTime or PickaxeClip.CONTACT_TIME"))
        self.assertLess(loop.index(guard), loop.index("local pose = PickaxeClip.sampleStrikeR6(state.swingStage or 1, state.elapsed)"))


if __name__ == "__main__":
    unittest.main()
