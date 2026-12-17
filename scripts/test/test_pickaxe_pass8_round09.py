"""Pass 8 round 9: PickaxeSwing.flatAimYaw rejects NaN components."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass8Round09Test(unittest.TestCase):
    def test_flat_aim_yaw_rejects_nan(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "PickaxeSwing.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeSwing.flatAimYaw(aim): number?"):code.index("function PickaxeSwing.faceAim(character, aim): boolean")]
        self.assertIn("local ax = tonumber(aim.X)", fn)
        self.assertIn("local az = tonumber(aim.Z)", fn)
        self.assertIn("if not ax or not az or ax ~= ax or az ~= az then", fn)
        self.assertIn("return nil", fn)
        self.assertIn("local flat = Vector3.new(ax, 0, az)", fn)
        self.assertNotIn("tonumber(aim.X) or 0", fn)


if __name__ == "__main__":
    unittest.main()
