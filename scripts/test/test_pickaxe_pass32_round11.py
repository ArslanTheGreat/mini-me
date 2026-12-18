"""Pass 32 round 11: PickaxeJuiceClient.impactFrameFlash refuses a non-number max rate before tonumber."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass32Round11Test(unittest.TestCase):
    def test_round_11_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function impactFrameFlash()"):code.index("local function shake(heavy: boolean)")]
        guard = 'if type(CONFIG.impactFrameMaxPerSecond) ~= "number" and type(CONFIG.impactFrameMaxPerSecond) ~= "string" then'
        self.assertIn(guard, fn)
        self.assertIn("CONFIG.impactFrameMaxPerSecond = nil", fn)
        read = "local maxPerSecond = tonumber(CONFIG.impactFrameMaxPerSecond) or 3"
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
