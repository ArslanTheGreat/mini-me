"""Pickaxe feel pass 68 round 08: break blow deepens crescent bow (TEST ONLY)."""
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


class PickaxeFeelPass68Round08Test(unittest.TestCase):
    def test_round_08_slash_break_bow(self) -> None:
        j = code(JUICE)
        self.assertIn("slashBreakBow = 0.03,", j)
        c = code(CLIENT)
        slash = c[c.index("local function slash"):c.index("local function sparks")]
        for s in (
            "local breakBow = math.clamp(finiteNumber(CONFIG.slashBreakBow, 0.03), 0, 0.15)",
            "slashCrescentBow = math.clamp(slashCrescentBow * (1 + breakBow), 0, 0.2)",
        ):
            self.assertIn(s, slash)
        self.assertLess(slash.index("local slashCrescentBow = math.clamp(finiteNumber(CONFIG.slashCrescentBow, 0.05), 0, 0.2)"), slash.index("local breakBow = math.clamp(finiteNumber(CONFIG.slashBreakBow, 0.03), 0, 0.15)"))
        self.assertLess(slash.index("slashCrescentBow = math.clamp(slashCrescentBow * (1 + breakBow), 0, 0.2)"), slash.index("arc.CFrame = arc.CFrame - look * (math.sin(math.pi * t) * slashCrescentBow)"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
