"""Pass 34 round 12: PickaxeJuiceClient.showBannerNow refuses non-number bannerSeconds"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass34Round12Test(unittest.TestCase):
    def test_round_12_banner_seconds(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function showBannerNow(text: string)"):code.index("local function showBanner(text: string)")]
        guard = 'if type(CONFIG.bannerSeconds) ~= "number" and type(CONFIG.bannerSeconds) ~= "string" then'
        self.assertIn(guard, fn)
        self.assertIn("CONFIG.bannerSeconds = nil", fn)
        read = "local bannerSeconds = tonumber(CONFIG.bannerSeconds) or 2.4"
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
