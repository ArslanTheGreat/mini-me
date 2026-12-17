"""Pass 8 round 8: MineLifeClient.startStrike falls back from a NaN or zero camera aim."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass8Round08Test(unittest.TestCase):
    def test_client_aim_falls_back(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "MineLifeClient.luau").read_text(encoding="utf-8"))
        start = code[code.index("local function startStrike(stage: number)"):code.index("local function swingGap(): number")]
        self.assertIn("local rawAim = if camera then camera.CFrame.LookVector else Vector3.new(0, 0, -1)", start)
        self.assertIn("local aim = rawAim", start)
        self.assertIn("aim.Magnitude < 0.1 then", start)
        self.assertIn("aim = Vector3.new(0, 0, -1)", start)
        self.assertLess(start.index("aim.Magnitude < 0.1 then"), start.index("PickaxeSwing.faceAim(ch, aim)"))


if __name__ == "__main__":
    unittest.main()
