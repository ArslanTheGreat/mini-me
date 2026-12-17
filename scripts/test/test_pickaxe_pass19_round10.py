"""Pass 19 round 10: PickaxeJuiceClient.impactFrameFlash sanitizes impactFrameMaxPerSecond."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass19Round10Test(unittest.TestCase):
    def test_impact_frame_rate_limit_is_sanitized(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function impactFrameFlash()"):code.index("local function shake(heavy: boolean)")]
        read = "local maxPerSecond = tonumber(CONFIG.impactFrameMaxPerSecond) or 3"
        guard = "if maxPerSecond ~= maxPerSecond or maxPerSecond < 1 or math.abs(maxPerSecond) == math.huge then"
        floor = "maxPerSecond = math.floor(maxPerSecond)"
        use = "if #impactTimes >= maxPerSecond then"
        self.assertIn(read, fn)
        self.assertIn(guard, fn)
        self.assertIn(floor, fn)
        self.assertIn(use, fn)
        self.assertNotIn("if #impactTimes >= CONFIG.impactFrameMaxPerSecond then", fn)
        self.assertLess(fn.index(read), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(floor))
        self.assertLess(fn.index(floor), fn.index(use))


if __name__ == "__main__":
    unittest.main()
