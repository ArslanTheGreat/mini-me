"""Movement audit pass 1 round 11: MoveClip helpers read UPGRADE_CFG instead of hardcoded numbers.

Test only; no Studio Play claim.
"""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIP = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "MoveClip.luau"


def strip_comments(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class MovementPass1Round11Test(unittest.TestCase):
    def test_upgrade_cfg_drives_side_angle_warp_swing_settle_and_twist(self) -> None:
        code = strip_comments(CLIP.read_text(encoding="utf-8"))
        side = code[code.index("function MoveClip.sideAngle"):code.index("function MoveClip.warpPhase")]
        self.assertIn("local cfg = MoveClip.UPGRADE_CFG", side)
        self.assertIn("cfg.sideSpeed", side)
        self.assertIn("cfg.sideAngle * l * q", side)
        warp = code[code.index("function MoveClip.warpPhase"):code.index("function MoveClip.swingAt")]
        self.assertIn("local cfg = MoveClip.UPGRADE_CFG", warp)
        self.assertIn("cfg.warp", warp)
        swing = code[code.index("function MoveClip.swingAt"):code.index("function MoveClip.settleScale")]
        self.assertIn("local cfg = MoveClip.UPGRADE_CFG", swing)
        self.assertIn("cfg.overshoot", swing)
        settle = code[code.index("function MoveClip.settleScale"):code.index("function MoveClip.pose(")]
        self.assertIn("local cfg = MoveClip.UPGRADE_CFG", settle)
        self.assertIn("cfg.settleSeconds", settle)
        self.assertIn("cfg.settleOvershoot", settle)
        pose = code[code.index("function MoveClip.upgradePose"):code.index("MoveClip.DIRECTIONS")]
        self.assertIn("local twist = -(MoveClip.UPGRADE_CFG.twist or 8) * math.sin(tau * u) * amount", pose)


if __name__ == "__main__":
    unittest.main()
