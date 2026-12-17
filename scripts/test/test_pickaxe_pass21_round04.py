"""Pass 21 round 4: PickaxeSwing.faceAim refuses an infinite Health body."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass21Round04Test(unittest.TestCase):
    def test_face_aim_refuses_infinite_health(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeSwing.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeSwing.faceAim(character, aim): boolean"):code.index("PickaxeSwing.Players = Players")]
        old = 'if hum and type(hum.Health) == "number" and not (hum.Health > 0) then'
        guard = 'if hum and type(hum.Health) == "number" and math.abs(hum.Health) == math.huge then'
        sit = "if hum and (hum.Sit == true or hum.PlatformStand == true) then"
        self.assertIn(old, fn)
        self.assertIn(guard, fn)
        self.assertLess(fn.index(old), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(sit))
        self.assertIn("return false", fn[fn.index(guard):fn.index(sit)])

if __name__ == "__main__":
    unittest.main()
