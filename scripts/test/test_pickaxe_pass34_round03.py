"""Pass 34 round 3: PickaxeSwing.camShake uses liveHealth consistently"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass34Round03Test(unittest.TestCase):
    def test_round_03_cam_shake_live_health(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeSwing.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function camShake(character)"):code.index("local function fireImpact")]
        self.assertIn("not (liveHealth > 0)", fn)
        self.assertNotIn("not (live.Health > 0)", fn)
        self.assertLess(fn.index("local liveHealth = live and live.Health"), fn.index("not (liveHealth > 0)"))


if __name__ == "__main__":
    unittest.main()
