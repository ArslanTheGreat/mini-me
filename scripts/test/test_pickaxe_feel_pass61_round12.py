"""Pickaxe feel pass 61 round 12: the break shade sinks slightly as it collapses (TEST ONLY)."""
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


class PickaxeFeelPass61Round12Test(unittest.TestCase):
    def test_round_12_break_shade_drop(self) -> None:
        j = code(JUICE)
        self.assertIn("breakShadeDrop = 0.06,", j)
        c = code(CLIENT)
        fn = c[c.index("local function breakShade"):c.index("local function onImpact")]
        for s in (
            "local drop = math.clamp(finiteNumber(CONFIG.breakShadeDrop, 0.06), 0, 0.25)",
            "local sunk = part.CFrame - Vector3.new(0, drop, 0)",
            "CFrame = sunk,",
        ):
            self.assertIn(s, fn)
        self.assertLess(fn.index("part.CFrame = CFrame.lookAt(at, at + look)"), fn.index("local sunk = part.CFrame - Vector3.new(0, drop, 0)"))
        self.assertGreaterEqual(fn.count("CFrame = sunk,"), 2)
        self.assertIn('print("[Juice] feel pass 61 ready: shoulder rest tilt/bend/nod/back/side, slash core white/center lift/tail glow, weak spot grow/tint, break dust lift and shade drop")', c)
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
