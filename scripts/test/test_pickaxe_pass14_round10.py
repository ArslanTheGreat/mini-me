"""Pass 14 round 10: PickaxeSwing.flatAimYaw rejects a flat aim whose magnitude overflows."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass14Round10Test(unittest.TestCase):
    def test_flat_aim_yaw_rejects_overflowing_magnitude(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeSwing.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeSwing.flatAimYaw(aim): number?"):code.index("function PickaxeSwing.faceAim(character, aim): boolean")]
        guard = "if flat.Magnitude == math.huge or flat.Magnitude ~= flat.Magnitude then"
        self.assertIn(guard, fn)
        self.assertIn("return nil", fn[fn.index(guard):])
        self.assertLess(fn.index("local flat = Vector3.new(ax, 0, az)"), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index("flat = flat.Unit"))


if __name__ == "__main__":
    unittest.main()
