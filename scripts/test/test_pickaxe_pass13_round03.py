"""Pass 13 round 3: PickaxeSwing.faceAim refuses a non-number Health."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass13Round03Test(unittest.TestCase):
    def test_face_aim_refuses_non_number_health(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeSwing.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeSwing.faceAim(character, aim): boolean"):code.index("PickaxeSwing.Players = Players")]
        self.assertIn('if hum and type(hum.Health) ~= "number" then', fn)
        self.assertIn('if hum and type(hum.Health) == "number" and not (hum.Health > 0) then', fn)
        self.assertLess(fn.index('if hum and type(hum.Health) ~= "number" then'), fn.index('if hum and type(hum.Health) == "number" and not (hum.Health > 0) then'))


if __name__ == "__main__":
    unittest.main()
