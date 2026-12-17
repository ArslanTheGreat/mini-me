"""Pass 3 round 1: juice hit shake is opt-in through /shake like the swing."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass3Round01Test(unittest.TestCase):
    def test_shake_requires_cam_shake_opt_in(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function shake(heavy: boolean)"):code.index("local function flash(")]
        self.assertIn('if not Juice.on("shake") then', fn)
        self.assertIn('if player:GetAttribute("HG_CamShake") ~= true then', fn)
        self.assertLess(fn.index('Juice.on("shake")'), fn.index('HG_CamShake'))
        self.assertLess(fn.index('HG_CamShake'), fn.index("state.shakeToken += 1"))
        self.assertNotIn("CameraOffset", code.split("local function shake")[0])


if __name__ == "__main__":
    unittest.main()
