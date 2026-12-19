"""Pass 21 round 14: MineLifeClient.drawHealth treats a NaN Mine_Health as full."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass21Round14Test(unittest.TestCase):
    def test_draw_health_nan_fallback(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/MineLifeClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function drawHealth()"):code.index('player:GetAttributeChangedSignal("Mine_Health"):Connect(drawHealth)')]
        guard = 'if type(h) ~= "number" or h ~= h then h = 100 end'
        clamp = "h = math.clamp(h, 0, 100)"
        self.assertIn(guard, fn)
        self.assertIn(clamp, fn)
        self.assertLess(fn.index("local h = player:GetAttribute(\"Mine_Health\")"), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(clamp))

if __name__ == "__main__":
    unittest.main()
