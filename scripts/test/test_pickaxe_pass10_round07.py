"""Pass 10 round 7: PickaxeSwing.flatAimYaw rejects infinite X or Z components."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass10Round07Test(unittest.TestCase):
    def test_flat_aim_yaw_rejects_infinite(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeSwing.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeSwing.flatAimYaw(aim): number?"):code.index("function PickaxeSwing.faceAim(character, aim): boolean")]
        self.assertIn("if not ax or not az or ax ~= ax or az ~= az then", fn)
        guard = "if ax == math.huge or ax == -math.huge or az == math.huge or az == -math.huge then"
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("local flat = Vector3.new(ax, 0, az)"))
        self.assertGreaterEqual(fn.count("return nil"), 2)


if __name__ == "__main__":
    unittest.main()
