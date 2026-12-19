"""Pickaxe feel pass 69 round 08: break blow fuller centre (TEST ONLY)."""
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


class PickaxeFeelPass69Round08Test(unittest.TestCase):
    def test_round_08_slash_break_center(self) -> None:
        j = code(JUICE)
        self.assertIn("slashBreakCenterWidth = 0.08,", j)
        c = code(CLIENT)
        slash = c[c.index("local function slash"):c.index("local function sparks")]
        for s in (
            "local breakCenter = if state.impactBreaking == true then math.clamp(finiteNumber(CONFIG.slashBreakCenterWidth, 0.08), 0, 0.2) else 0",
            "arc.Size = Vector3.new(arc.Size.X, arc.Size.Y * (1 + centerBand * breakCenter), arc.Size.Z)",
        ):
            self.assertIn(s, slash)
        self.assertLess(slash.index("arc.Size = Vector3.new(arc.Size.X, arc.Size.Y * (1 + centerBand * centerWidth), arc.Size.Z)"), slash.index("local breakCenter = if state.impactBreaking == true then math.clamp(finiteNumber(CONFIG.slashBreakCenterWidth, 0.08), 0, 0.2) else 0"))
        self.assertLess(slash.index("arc.Size = Vector3.new(arc.Size.X, arc.Size.Y * (1 + centerBand * breakCenter), arc.Size.Z)"), slash.index("arc.CFrame = basis * CFrame.new(radial.X * radius, radial.Y * radius, -0.08)"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
