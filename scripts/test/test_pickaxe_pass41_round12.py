"""Pass 41 round 12: PickaxeJuiceClient.showBannerNow non-string text returns"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass41Round12Test(unittest.TestCase):
    def test_round_12(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index('local function showBannerNow(text: string)'):code.index('local function showBanner(text: string)')]
        for s in ['if type(text) ~= "string" then', 'return', 'banner.Text = text']:
            self.assertIn(s, fn)
        self.assertLess(fn.index('if type(text) ~= "string" then'), fn.index('banner.Text = text'), "guard must come before the read")
        self.assertLess(fn.index('return'), fn.index('banner.Text = text'))

if __name__ == "__main__":
    unittest.main()
