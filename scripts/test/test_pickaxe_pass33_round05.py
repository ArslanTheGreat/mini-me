"""Pass 33 round 5: PickaxeJuiceClient slash, sparks and impactFrameFlash refuse a non-number stage attribute before tonumber.

New in pass 33: pass 32 guarded slashSeconds, sparkCount and max rate; the raw HG_ImpactStage and HG_ComboStage read still reached tonumber directly."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass33Round05Test(unittest.TestCase):
    def test_round_05_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        guard = 'if type(rawStage) ~= "number" and type(rawStage) ~= "string" then'
        self.assertGreaterEqual(code.count(guard), 3)
        for start, end in (("local function slash", "local function sparks"), ("local function sparks", "local function impactFrameFlash"), ("local function impactFrameFlash", "local function hitSound")):
            fn = code[code.index(start):code.index(end)]
            self.assertIn(guard, fn)
            self.assertLess(fn.index(guard), fn.index("stage = tonumber(rawStage) or 1"))


if __name__ == "__main__":
    unittest.main()
