"""Pass 52 round 13: PickaxeJuiceClient.floatNumber refuses a malformed slot token."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass52Round13Test(unittest.TestCase):
    def test_round_13(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function floatNumber(at: Vector3"):code.index("local function bannerWidth")]
        guard = 'if type(slot.token) ~= "number" or slot.token ~= slot.token or math.abs(slot.token) == math.huge then'
        reset = "slot.token = 0"
        use = "slot.token += 1"
        for s in (guard, reset, use):
            self.assertIn(s, fn)
        self.assertLess(fn.index(guard), fn.index(reset))
        self.assertLess(fn.index(reset), fn.index(use))


if __name__ == "__main__":
    unittest.main()
