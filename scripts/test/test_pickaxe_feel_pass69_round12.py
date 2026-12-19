"""Pickaxe feel pass 69 round 12: break blow trailing stagger and print (TEST ONLY)."""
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


class PickaxeFeelPass69Round12Test(unittest.TestCase):
    def test_round_12_slash_break_stagger(self) -> None:
        j = code(JUICE)
        self.assertIn("slashBreakStagger = 0.004,", j)
        c = code(CLIENT)
        slash = c[c.index("local function slash"):c.index("local function sparks")]
        for s in (
            "local breakStagger = math.clamp(finiteNumber(CONFIG.slashBreakStagger, 0.004), 0, 0.02)",
            "stagger = stagger + breakStagger",
        ):
            self.assertIn(s, slash)
        self.assertLess(slash.index("local stagger = math.clamp(finiteNumber(CONFIG.slashStagger, 0.012), 0, 0.05)"), slash.index("local breakStagger = math.clamp(finiteNumber(CONFIG.slashBreakStagger, 0.004), 0, 0.02)"))
        self.assertLess(slash.index("stagger = stagger + breakStagger"), slash.index("local delay = order * stagger"))
        self.assertIn('print("[Juice] feel pass 69 ready:', c)
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
