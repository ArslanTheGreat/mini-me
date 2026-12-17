"""Pass 12 round 5: PickaxeCarry.targetFor rejects non-number or infinite Health."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass12Round05Test(unittest.TestCase):
    def test_target_for_rejects_bad_health(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeCarry.targetFor"):code.index("local state = nil")]
        self.assertIn('local health = hum.Health', fn)
        self.assertIn('if type(health) ~= "number" or not (health > 0) or health == math.huge then', fn)
        self.assertLess(fn.index("local health = hum.Health"), fn.index('if hum.Sit == true or hum.PlatformStand == true then'))


if __name__ == "__main__":
    unittest.main()
