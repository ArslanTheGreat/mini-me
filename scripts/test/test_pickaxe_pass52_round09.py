"""Pass 52 round 09: PickaxeSwing.camShake refuses a malformed token map value."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass52Round09Test(unittest.TestCase):
    def test_round_09(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeSwing.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function camShake(character)"):code.index("local function fireImpact")]
        local = "local previous = camShakeToken[character]"
        guard = 'if type(previous) ~= "number" or previous ~= previous or math.abs(previous) == math.huge then'
        reset = "camShakeToken[character] = 0"
        use = "camShakeToken[character] = (camShakeToken[character] or 0) + 1"
        for s in (local, guard, reset, use):
            self.assertIn(s, fn)
        self.assertLess(fn.index(local), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(reset))
        self.assertLess(fn.index(reset), fn.index(use))


if __name__ == "__main__":
    unittest.main()
