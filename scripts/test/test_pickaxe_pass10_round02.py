"""Pass 10 round 2: PickaxeSwing.faceAim refuses a character with no Humanoid."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass10Round02Test(unittest.TestCase):
    def test_face_aim_requires_humanoid(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeSwing.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeSwing.faceAim(character, aim): boolean"):code.index("PickaxeSwing.Players = Players")]
        self.assertIn('local hum = character:FindFirstChildOfClass("Humanoid")', fn)
        self.assertIn("if not hum then", fn)
        self.assertLess(fn.index("if not hum then"), fn.index("return false", fn.index("if not hum then")))
        self.assertLess(fn.index("return false", fn.index("if not hum then")), fn.index('local root = character:FindFirstChild("HumanoidRootPart")'))
        self.assertIn('if hum and type(hum.Health) == "number" and not (hum.Health > 0) then', fn)


if __name__ == "__main__":
    unittest.main()
