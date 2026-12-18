"""Pickaxe feel pass 58 round 11: rock chips tumble as they fly out and drop (TEST ONLY)."""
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


class PickaxeFeelPass58Round11Test(unittest.TestCase):
    def test_round_11_chip_spin(self) -> None:
        j = code(JUICE)
        self.assertIn("PickaxeJuice.FEEL_PASS_58 = 58", j)
        self.assertIn("chipSpin = 40,", j)
        c = code(CLIENT)
        chips = c[c.index("local function chips"):c.index("local hitSoundRoot")]
        for s in (
            "local chipFall = math.clamp(finiteNumber(CONFIG.chipFall, 0.24), 0, 0.8)",
            "local chipSpin = math.clamp(finiteNumber(CONFIG.chipSpin, 40), 0, 90)",
            "CFrame = chip.CFrame * CFrame.new(away * 1.6) * CFrame.Angles(0, 0, math.rad(chipSpin)),",
        ):
            self.assertIn(s, chips)
        self.assertLess(chips.index("local chipFall = math.clamp(finiteNumber(CONFIG.chipFall, 0.24), 0, 0.8)"), chips.index("local chipSpin = math.clamp(finiteNumber(CONFIG.chipSpin, 40), 0, 90)"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
