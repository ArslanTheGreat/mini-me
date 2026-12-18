"""Pass 29 round 1: PickaxeSwing.camShake stops on a non-number or infinite Health body."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass29Round01Test(unittest.TestCase):
    def test_round_01_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeSwing.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function camShake(character)"):code.index("local function fireImpact")]
        self.assertIn("local liveHealth = live and live.Health", fn)
        guard = "type(liveHealth) ~= \"number\" or liveHealth ~= liveHealth or math.abs(liveHealth) == math.huge"
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("live.CameraOffset"))


if __name__ == "__main__":
    unittest.main()
