"""Pass 14 round 9: PickaxeSwing.faceAim refuses infinite Health."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass14Round09Test(unittest.TestCase):
    def test_face_aim_refuses_infinite_health(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeSwing.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeSwing.faceAim(character, aim): boolean"):code.index("PickaxeSwing.Players = Players")]
        guard = 'if hum and type(hum.Health) == "number" and (hum.Health == math.huge or hum.Health == -math.huge) then'
        self.assertIn(guard, fn)
        self.assertIn("return false", fn[fn.index(guard):])
        self.assertLess(fn.index("if hum and type(hum.Health) == \"number\" and not (hum.Health > 0) then"), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index("if hum and (hum.Sit == true or hum.PlatformStand == true) then"))


if __name__ == "__main__":
    unittest.main()
