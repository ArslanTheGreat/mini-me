"""Pass 21 round 5: PickaxeSwing.faceAim refuses a non-finite root position."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass21Round05Test(unittest.TestCase):
    def test_face_aim_refuses_non_finite_root(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeSwing.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeSwing.faceAim(character, aim): boolean"):code.index("PickaxeSwing.Players = Players")]
        read = "local pos = root.Position"
        guard = "if pos.X ~= pos.X or pos.Y ~= pos.Y or pos.Z ~= pos.Z or math.abs(pos.X) == math.huge or math.abs(pos.Y) == math.huge or math.abs(pos.Z) == math.huge then"
        write = "root.CFrame = CFrame.new(pos) * CFrame.Angles(0, rad, 0)"
        yaw = "local deg = PickaxeSwing.flatAimYaw(aim)"
        for line in (read, guard, write):
            self.assertIn(line, fn)
        self.assertLess(fn.index("if not root or not root:IsA(\"BasePart\") then"), fn.index(read))
        self.assertLess(fn.index(read), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(yaw))
        self.assertIn("return false", fn[fn.index(guard):fn.index(yaw)])
        self.assertLess(fn.index(yaw), fn.index(write))

if __name__ == "__main__":
    unittest.main()
