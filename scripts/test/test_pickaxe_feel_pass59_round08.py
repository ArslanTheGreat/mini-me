"""Pickaxe feel pass 59 round 08: the middle of the slash thickens slightly so the crescent reads fuller (TEST ONLY)."""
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


class PickaxeFeelPass59Round08Test(unittest.TestCase):
    def test_round_08_slash_center_width(self) -> None:
        j = code(JUICE)
        self.assertIn("PickaxeJuice.FEEL_PASS_59 = 59", j)
        self.assertIn("slashCenterWidth = 0.06,", j)
        c = code(CLIENT)
        slash = c[c.index("local function slash"):c.index("local function sparks")]
        for s in (
            "arc.Size = Vector3.new(arc.Size.X, arc.Size.Y * (1 - (1 - t) * tailThin), arc.Size.Z)",
            "local centerWidth = math.clamp(finiteNumber(CONFIG.slashCenterWidth, 0.06), 0, 0.2)",
            "local centerBand = 1 - math.abs(t - 0.5) * 2",
            "arc.Size = Vector3.new(arc.Size.X, arc.Size.Y * (1 + centerBand * centerWidth), arc.Size.Z)",
        ):
            self.assertIn(s, slash)
        self.assertLess(slash.index("arc.Size = Vector3.new(arc.Size.X, arc.Size.Y * (1 - (1 - t) * tailThin), arc.Size.Z)"), slash.index("local centerWidth = math.clamp(finiteNumber(CONFIG.slashCenterWidth, 0.06), 0, 0.2)"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
