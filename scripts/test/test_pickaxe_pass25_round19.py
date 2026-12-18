"""Pass 25 round 19: PickaxeSwing.faceAim refuses a non-number Health body."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass25Round19Test(unittest.TestCase):
    def test_round_19_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeSwing.luau").read_text(encoding="utf-8"))
        fn = code[code.index('function PickaxeSwing.faceAim(character, aim): boolean'):code.index('PickaxeSwing.Players = Players')]
        lines = [
        'if hum and type(hum.Health) == "number" and math.abs(hum.Health) == math.huge then',
        'if hum and type(hum.Health) ~= "number" then',
        'if hum and (hum.Sit == true or hum.PlatformStand == true) then',
        ]
        for line in lines:
            self.assertIn(line, fn)
        order = [fn.index(line) for line in lines]
        self.assertEqual(order, sorted(order))


if __name__ == "__main__":
    unittest.main()
