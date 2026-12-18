"""Pickaxe feel pass 57 round 10: the fresh crack core stays a touch whiter against dark rock (TEST ONLY)."""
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


class PickaxeFeelPass57Round10Test(unittest.TestCase):
    def test_round_10_crack_white_core(self) -> None:
        j = code(JUICE)
        self.assertIn("impactCrackWhite = 0.18,", j)
        c = code(CLIENT)
        crack = c[c.index("local function impactCrack"):c.index("local function impactRing")]
        for s in (
            "local crackWhite = math.clamp(finiteNumber(CONFIG.impactCrackWhite, 0.18), 0, 0.6)",
            "crackColour = crackColour:Lerp(Color3.fromRGB(255, 255, 255), crackWhite)",
        ):
            self.assertIn(s, crack)
        self.assertLess(crack.index("local crackWhite"), crack.index("if oreHit then"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
