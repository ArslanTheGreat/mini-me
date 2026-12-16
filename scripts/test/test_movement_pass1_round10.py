"""Movement audit pass 1 round 10: MoveClip stride matches upgraded hip angles and ground-lock phase.

Test only; no Studio Play claim.
"""
from __future__ import annotations

import math
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIP = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "MoveClip.luau"


def strip_comments(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class MovementPass1Round10Test(unittest.TestCase):
    def test_stride_and_phase_helper_follow_upgraded_hips(self) -> None:
        raw = CLIP.read_text(encoding="utf-8")
        code = strip_comments(raw)
        self.assertIn("MoveClip.LEG_LENGTH = 2", code)
        stride = code[code.index("MoveClip.STRIDE = {"):code.index("MoveClip.CYCLE")]
        walk = float(re.search(r"walk\s*=\s*([\d.]+)", stride).group(1))
        run = float(re.search(r"run\s*=\s*([\d.]+)", stride).group(1))
        self.assertAlmostEqual(8 * math.sin(math.radians(30)), walk, places=2)
        self.assertAlmostEqual(8 * math.sin(math.radians(44)), run, places=2)
        self.assertIn("function MoveClip.strideFor(name: string): number", code)
        self.assertIn("function MoveClip.phaseStep(phase: number, dt: number, speed: number, name: string): number", code)
        helper = code[code.index("function MoveClip.strideFor"):code.index("function MoveClip.pose(")]
        self.assertIn("MoveClip.UPGRADE_CFG[name]", helper)
        self.assertIn("math.sin(math.rad(hip))", helper)
        self.assertIn("speed", code[code.index("function MoveClip.phaseStep"):code.index("function MoveClip.pose(")])
        self.assertIn("stride", code[code.index("function MoveClip.phaseStep"):code.index("function MoveClip.pose(")])


if __name__ == "__main__":
    unittest.main()
