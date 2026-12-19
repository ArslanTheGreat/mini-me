"""Pass 32 round 14: PickaxeCarry.step refuses a non-number BLEND_SECONDS before tonumber."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass32Round14Test(unittest.TestCase):
    def test_round_14_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeCarry.step(dt)"):code.index("local bound = false")]
        guard = 'if type(PickaxeCarry.BLEND_SECONDS) ~= "number" and type(PickaxeCarry.BLEND_SECONDS) ~= "string" then'
        self.assertIn(guard, fn)
        self.assertIn("PickaxeCarry.BLEND_SECONDS = nil", fn)
        read = "local blend = tonumber(PickaxeCarry.BLEND_SECONDS)"
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
