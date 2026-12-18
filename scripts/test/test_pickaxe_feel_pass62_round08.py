"""Pickaxe feel pass 62 round 08: break shade edge lifts off dark rock (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
JUICE = ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau"
JUICE_MAP = ROOT / "projects/hidden-gems/Shared/PickaxeJuice.luau"
CLIENT = ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau"
CLIENT_MAP = ROOT / "projects/hidden-gems/Client/PickaxeJuiceClient.luau"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class PickaxeFeelPass62Round08Test(unittest.TestCase):
    def test_round_08_break_shade_edge(self) -> None:
        j = code(JUICE)
        self.assertIn("breakShadeEdge = 0.12,", j)
        c = code(CLIENT)
        fn = c[c.index("local function breakShade"):c.index("local function onImpact")]
        for s in (
            "local shadeEdge = math.clamp(finiteNumber(CONFIG.breakShadeEdge, 0.12), 0, 0.4)",
            "shadeColour = shadeColour:Lerp(Color3.fromRGB(92, 82, 70), shadeEdge)",
            "part.Color = shadeColour",
        ):
            self.assertIn(s, fn)
        self.assertLess(fn.index("local shadeColour = if typeof(CONFIG.breakShadeColour)"), fn.index("local shadeEdge = math.clamp(finiteNumber(CONFIG.breakShadeEdge, 0.12), 0, 0.4)"))
        self.assertLess(fn.index("shadeColour = shadeColour:Lerp(Color3.fromRGB(92, 82, 70), shadeEdge)"), fn.index("part.Color = shadeColour"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
