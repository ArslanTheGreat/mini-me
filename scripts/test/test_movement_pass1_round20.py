"""Movement audit pass 1 round 20: FootDust stops the old body's step sound on body change or loss.

Test only; no Studio Play claim.
"""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DUST = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "FootDust.luau"


def strip_comments(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class MovementPass1Round20Test(unittest.TestCase):
    def test_body_change_and_missing_body_stop_step_sound(self) -> None:
        code = strip_comments(DUST.read_text(encoding="utf-8"))
        step = code[code.index("local function step(dt: number)"):code.index("local running = false")]
        missing = step[step.index("if not (character and humanoid and root) then"):step.index("if humanoid ~= state.humanoid then")]
        self.assertIn("stopStepSounds()", missing)
        changed = step[step.index("if humanoid ~= state.humanoid then"):step.index("if humanoid.Health <= 0 then")]
        self.assertIn("stopStepSounds()", changed)
        self.assertIn("state.protectUntil = 0", changed)


if __name__ == "__main__":
    unittest.main()
