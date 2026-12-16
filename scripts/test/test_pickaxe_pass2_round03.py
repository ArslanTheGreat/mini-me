"""Pass 2 round 3: clearLook cancels the rare banner timer and queue on death/respawn."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
JUICE = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "PickaxeJuiceClient.luau"


def strip_comments(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass2Round03Test(unittest.TestCase):
    def test_banner_cleared_and_token_guarded(self) -> None:
        code = strip_comments(JUICE.read_text(encoding="utf-8"))
        clear = code[code.index("local function clearLook()"):code.index("local p = hitPool")]
        self.assertIn("clearBanner()", clear)
        banner = code[code.index("local function showBannerNow(text: string)"):code.index("local function showBanner(text: string)")]
        self.assertIn("local token = bannerToken", banner)
        self.assertGreaterEqual(banner.count("if token ~= bannerToken then"), 2)
        self.assertIn("clearBanner = function()", code)
        cb = code[code.index("clearBanner = function()"):code.index("local function showBannerNow(text: string)")]
        self.assertIn("bannerToken += 1", cb)
        self.assertIn("banner.Visible = false", cb)
        self.assertIn("table.clear(bannerQueue)", cb)


if __name__ == "__main__":
    unittest.main()
