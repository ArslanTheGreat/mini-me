"""Pickaxe feel pass 69 round 07: break blow thickens arc (TEST ONLY)."""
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


class PickaxeFeelPass69Round07Test(unittest.TestCase):
    def test_round_07_slash_break_thick(self) -> None:
        j = code(JUICE)
        self.assertIn("slashBreakThick = 0.10,", j)
        c = code(CLIENT)
        slash = c[c.index("local function slash"):c.index("local function sparks")]
        for s in (
            "local breakThick = math.clamp(finiteNumber(CONFIG.slashBreakThick, 0.10), 0, 0.3)",
            "thin = thin * (1 + breakThick)",
        ):
            self.assertIn(s, slash)
        self.assertLess(slash.index("local thin = thickness * (1 - taper * (1 - t))"), slash.index("local breakThick = math.clamp(finiteNumber(CONFIG.slashBreakThick, 0.10), 0, 0.3)"))
        self.assertLess(slash.index("thin = thin * (1 + breakThick)"), slash.index("arc.Size = Vector3.new(length * scaleFrom, thin * scaleFrom, slashDepth * scaleFrom)"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
