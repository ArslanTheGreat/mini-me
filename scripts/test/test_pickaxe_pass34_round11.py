"""Pass 34 round 11: PickaxeJuiceClient.floatNumber refuses non-number numberSeconds"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass34Round11Test(unittest.TestCase):
    def test_round_11_number_seconds(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function floatNumber(at: Vector3, points: number, critical: boolean)"):code.index("local function bannerWidth(): number")]
        guard = 'if type(CONFIG.numberSeconds) ~= "number" and type(CONFIG.numberSeconds) ~= "string" then'
        self.assertIn(guard, fn)
        self.assertIn("CONFIG.numberSeconds = nil", fn)
        read = "local numberSeconds = tonumber(CONFIG.numberSeconds) or 0.7"
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
