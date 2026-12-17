"""Pass 19 round 18: PickaxeJuiceClient.bannerWidth treats NaN or infinite viewport width as the 320 fallback."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass19Round18Test(unittest.TestCase):
    def test_banner_width_rejects_non_finite_screen(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function bannerWidth(): number"):code.index("local banner = Instance.new(\"TextLabel\")")]
        self.assertIn("if type(screen) ~= \"number\" or screen ~= screen or screen <= 0 or math.abs(screen) == math.huge then", fn)
        self.assertIn("\t\tscreen = 320", fn)
        self.assertNotIn("if type(screen) ~= \"number\" or screen <= 0 then", fn)


if __name__ == "__main__":
    unittest.main()
