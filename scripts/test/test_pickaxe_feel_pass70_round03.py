"""Pickaxe feel pass 70 round 03: span floor keeps stage 3 arc from reading short (TEST ONLY)."""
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


class PickaxeFeelPass70Round03Test(unittest.TestCase):
    def test_round_03_slash_span_floor(self) -> None:
        j = code(JUICE)
        self.assertIn("slashSpanFloor = 0.94,", j)
        c = code(CLIENT)
        slash = c[c.index("local function slash"):c.index("local function sparks")]
        for s in (
            "local spanFloor = math.clamp(finiteNumber(CONFIG.slashSpanFloor, 0.94), 0.7, 1.0)",
            "span = math.max(span, math.rad(slashSpanDeg) * spanFloor)",
        ):
            self.assertIn(s, slash)
        self.assertLess(slash.index("span = span * (1 + breakSpan)"), slash.index("local spanFloor = math.clamp(finiteNumber(CONFIG.slashSpanFloor, 0.94), 0.7, 1.0)"))
        self.assertLess(slash.index("span = math.max(span, math.rad(slashSpanDeg) * spanFloor)"), slash.index("local tiltDeg"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
