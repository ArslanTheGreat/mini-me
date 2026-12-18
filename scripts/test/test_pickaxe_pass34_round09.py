"""Pass 34 round 9: PickaxeJuiceClient.sparks refuses non-number sparkSeconds"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass34Round09Test(unittest.TestCase):
    def test_round_09_sparks_seconds(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function sparks(at: Vector3, colour: Color3)"):code.index("local function impactFrameFlash()")]
        guard = 'if type(CONFIG.sparkSeconds) ~= "number" and type(CONFIG.sparkSeconds) ~= "string" then'
        self.assertIn(guard, fn)
        self.assertIn("CONFIG.sparkSeconds = nil", fn)
        read = "local seconds = tonumber(CONFIG.sparkSeconds) or 0.38"
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
