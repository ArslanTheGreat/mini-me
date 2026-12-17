"""Pass 19 round 17: PickaxeJuiceClient.showBannerNow sanitizes the banner seconds before task.delay."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass19Round17Test(unittest.TestCase):
    def test_banner_seconds_is_sanitized(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function showBannerNow(text: string)"):code.index("local function showBanner(text: string)")]
        lines = [
            "local bannerSeconds = tonumber(CONFIG.bannerSeconds) or 2.4",
            "if bannerSeconds ~= bannerSeconds or bannerSeconds <= 0 or math.abs(bannerSeconds) == math.huge then",
            "task.delay(bannerSeconds, function()",
        ]
        for line in lines:
            self.assertIn(line, fn)
        self.assertLess(fn.index(lines[0]), fn.index(lines[2]))
        self.assertNotIn("task.delay(CONFIG.bannerSeconds", fn)


if __name__ == "__main__":
    unittest.main()
