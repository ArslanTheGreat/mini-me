"""Pass 11 round 8: PickaxeSwing.faceAim rejects a non-finite root position."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass11Round08Test(unittest.TestCase):
    def test_face_aim_rejects_non_finite_root_position(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeSwing.luau").read_text(encoding="utf-8"))
        face = code[code.index("function PickaxeSwing.faceAim(character, aim): boolean"):code.rindex("PickaxeSwing.Players = Players")]
        self.assertIn("local rootPos = root.Position", face)
        self.assertIn("if rootPos.X ~= rootPos.X", face)
        self.assertIn("rootPos.X == math.huge", face)
        self.assertLess(face.index("local rootPos = root.Position"), face.index("local deg = PickaxeSwing.flatAimYaw(aim)"))
        self.assertIn("root.CFrame = CFrame.new(root.Position) * CFrame.Angles(0, rad, 0)", face)


if __name__ == "__main__":
    unittest.main()
