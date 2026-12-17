"""Pass 8 round 10: PickaxeSwing.faceAim refuses a removed, dead or ragdolled body."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass8Round10Test(unittest.TestCase):
    def test_face_aim_refuses_bad_body(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "PickaxeSwing.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeSwing.faceAim(character, aim): boolean"):code.index("PickaxeSwing.Players = Players")]
        self.assertIn("if not character or not character.Parent or not aim then", fn)
        self.assertIn("local hum = character:FindFirstChildOfClass(\"Humanoid\")", fn)
        self.assertIn("if hum and type(hum.Health) == \"number\" and not (hum.Health > 0) then", fn)
        self.assertIn("if hum and (hum.Sit == true or hum.PlatformStand == true) then", fn)
        self.assertLess(fn.index("not (hum.Health > 0)"), fn.index("local root = character:FindFirstChild(\"HumanoidRootPart\")"))


if __name__ == "__main__":
    unittest.main()
