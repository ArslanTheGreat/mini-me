"""Pickaxe feel pass 60 round 12: the breaking blow collapses a dark shade height first, then width (Mytheria) (TEST ONLY)."""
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


class PickaxeFeelPass60Round12Test(unittest.TestCase):
    def test_round_12_break_shade(self) -> None:
        j = code(JUICE)
        for s in ("breakShade = true,", "breakShadeSeconds = 0.20,", "breakShadeWidth = 0.9,", "breakShadeHeight = 1.1,"):
            self.assertIn(s, j)
        c = code(CLIENT)
        pool = c[c.index("local function ensurePool"):c.index("\nensurePool()")]
        for s in ('shade.Name = "HG_BreakShade"', "local shadeSlot = { part = nil, token = 0, tween = nil }", "table.insert(made.breakShades, shadeSlot)"):
            self.assertIn(s, pool)
        fn = c[c.index("local function breakShade"):c.index("local function onImpact")]
        for s in (
            "local seconds = math.clamp(finiteNumber(CONFIG.breakShadeSeconds, 0.20), 0.1, 0.5)",
            "local width = math.clamp(finiteNumber(CONFIG.breakShadeWidth, 0.9), 0.3, 2)",
            "local height = math.clamp(finiteNumber(CONFIG.breakShadeHeight, 1.1), 0.3, 2)",
            "local heightSeconds = seconds * 0.6",
            "local widthSeconds = seconds - heightSeconds",
            "Size = Vector3.new(width, 0.12, 0.02),",
            "Size = Vector3.new(0.12, 0.12, 0.02),",
        ):
            self.assertIn(s, fn)
        self.assertLess(fn.index("Size = Vector3.new(width, 0.12, 0.02),"), fn.index("Size = Vector3.new(0.12, 0.12, 0.02),"))
        self.assertIn("table.insert(made.breakShades", pool)
        impact = c[c.index("local function onImpact"):c.index("local function bindTool")]
        self.assertIn('runFx("break shade", breakShade, at)', impact)
        self.assertIn('feel pass 60 ready: shoulder rest pulse/push/lift/side/head, slash crest/rise/tail heat, weak spot shine, break dust and shade collapse', c)
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
