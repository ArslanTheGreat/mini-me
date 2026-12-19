"""Pickaxe feel pass 68 round 07: break blow widens slash span (TEST ONLY)."""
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


class PickaxeFeelPass68Round07Test(unittest.TestCase):
    def test_round_07_slash_break_span(self) -> None:
        j = code(JUICE)
        self.assertIn("slashBreakSpan = 0.08,", j)
        c = code(CLIENT)
        slash = c[c.index("local function slash"):c.index("local function sparks")]
        for s in (
            "local breakSpan = math.clamp(finiteNumber(CONFIG.slashBreakSpan, 0.08), 0, 0.25)",
            "if state.impactBreaking == true then",
            "span = span * (1 + breakSpan)",
        ):
            self.assertIn(s, slash)
        self.assertLess(slash.index("span = span * Juice.hitStreakSpan(state.hitHeat)"), slash.index("local breakSpan = math.clamp(finiteNumber(CONFIG.slashBreakSpan, 0.08), 0, 0.25)"))
        self.assertLess(slash.index("span = span * (1 + breakSpan)"), slash.index("local tiltDeg"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
