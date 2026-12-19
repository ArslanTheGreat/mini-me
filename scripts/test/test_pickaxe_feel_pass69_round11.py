"""Pickaxe feel pass 69 round 11: break blow lifts crest (TEST ONLY)."""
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


class PickaxeFeelPass69Round11Test(unittest.TestCase):
    def test_round_11_slash_break_crest(self) -> None:
        j = code(JUICE)
        self.assertIn("slashBreakCrest = 0.04,", j)
        c = code(CLIENT)
        slash = c[c.index("local function slash"):c.index("local function sparks")]
        for s in (
            "local breakCrest = math.clamp(finiteNumber(CONFIG.slashBreakCrest, 0.04), 0, 0.15)",
            "arc.CFrame = arc.CFrame + Vector3.new(0, bendBand * breakCrest, 0)",
        ):
            self.assertIn(s, slash)
        self.assertLess(slash.index("arc.CFrame = arc.CFrame + Vector3.new(0, bendBand * centerLift, 0)"), slash.index("local breakCrest = math.clamp(finiteNumber(CONFIG.slashBreakCrest, 0.04), 0, 0.15)"))
        self.assertLess(slash.index("arc.CFrame = arc.CFrame + Vector3.new(0, bendBand * breakCrest, 0)"), slash.index("arc.Color = safeColour"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
