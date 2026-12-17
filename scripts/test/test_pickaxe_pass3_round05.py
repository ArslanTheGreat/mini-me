"""Pass 3 round 5: banner fade tweens are cancelled when the banner clears."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass3Round05Test(unittest.TestCase):
    def test_banner_tween_cancelled_on_clear(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        self.assertIn("local bannerTween = nil", code)
        cb = code[code.index("clearBanner = function()"):code.index("local function showBannerNow(text: string)")]
        self.assertIn("if bannerTween then", cb)
        self.assertIn("bannerTween:Cancel()", cb)
        self.assertIn("bannerTween = nil", cb)
        show = code[code.index("local function showBannerNow(text: string)"):code.index("local function showBanner(text: string)")]
        self.assertIn("bannerTween = TweenService:Create(banner", show)
        self.assertGreaterEqual(show.count("bannerTween:Play()"), 2)
        self.assertNotIn("\n\tTweenService:Create(banner", show)


if __name__ == "__main__":
    unittest.main()
