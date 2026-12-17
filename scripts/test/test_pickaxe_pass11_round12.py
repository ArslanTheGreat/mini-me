"""Pass 11 round 12: MineLifeClient.drawHealth treats NaN health as full."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass11Round12Test(unittest.TestCase):
    def test_draw_health_treats_nan_as_full(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/MineLifeClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function drawHealth()"):code.index('player:GetAttributeChangedSignal("Mine_Health")')]
        self.assertIn("if type(h) ~= \"number\" then h = 100 end", fn)
        self.assertIn("if h ~= h then h = 100 end", fn)
        self.assertLess(fn.index("if type(h) ~= \"number\" then h = 100 end"), fn.index("if h ~= h then h = 100 end"))
        self.assertLess(fn.index("if h ~= h then h = 100 end"), fn.index("h = math.clamp(h, 0, 100)"))


if __name__ == "__main__":
    unittest.main()
