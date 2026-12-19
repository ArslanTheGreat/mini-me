"""Pickaxe feel pass 68 round 04: slash bow glint cap (TEST ONLY)."""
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


class PickaxeFeelPass68Round04Test(unittest.TestCase):
    def test_round_04_slash_bow_glint_cap(self) -> None:
        j = code(JUICE)
        self.assertIn("slashBowGlintCap = 0.03,", j)
        c = code(CLIENT)
        slash = c[c.index("local function slash"):c.index("local function sparks")]
        for s in (
            "bowGlint = math.min(bowGlint, math.clamp(finiteNumber(CONFIG.slashBowGlintCap, 0.03), 0, 0.1))",
            "arc.Transparency = math.max(0.02, arc.Transparency - bendBand * bowGlint)",
        ):
            self.assertIn(s, slash)
        self.assertLess(slash.index("local bowGlint = math.clamp(finiteNumber(CONFIG.slashBowGlint, 0.02), 0, 0.1)"), slash.index("bowGlint = math.min(bowGlint, math.clamp(finiteNumber(CONFIG.slashBowGlintCap, 0.03), 0, 0.1))"))
        self.assertLess(slash.index("bowGlint = math.min(bowGlint, math.clamp(finiteNumber(CONFIG.slashBowGlintCap, 0.03), 0, 0.1))"), slash.index("arc.Transparency = math.max(0.02, arc.Transparency - bendBand * bowGlint)"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
