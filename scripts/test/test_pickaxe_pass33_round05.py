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
        helper = 'local function swingStageNow(character, current): number'
        self.assertIn(helper, code)
        fn = code[code.index(helper):code.index("local function seamStageNow")]
        self.assertIn('if type(raw) ~= "number" and type(raw) ~= "string" then', fn)
        self.assertIn("local n = tonumber(raw)", fn)
        self.assertIn("math.clamp(math.floor(n), 1, 3)", fn)
        self.assertNotIn('type(rawStage) ~= "number"', code)
        for start, end in (("local function slash", "local function sparks"), ("local function sparks", "local function impactFrameFlash"), ("local function impactFrameFlash", "local function shake"), ("local function pickaxeHeadPoint()", "local function swingSlash()")):
            body = code[code.index(start):code.index(end)]
            self.assertIn("swingStageNow(", body)


if __name__ == "__main__":
    unittest.main()
