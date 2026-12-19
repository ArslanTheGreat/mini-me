"""Pickaxe feel pass 58 round 10: dust puffs drift a little wider as they fade (TEST ONLY)."""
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


class PickaxeFeelPass58Round10Test(unittest.TestCase):
    def test_round_10_dust_drift(self) -> None:
        j = code(JUICE)
        self.assertIn("PickaxeJuice.FEEL_PASS_58 = 58", j)
        self.assertIn("dustDrift = 0.18,", j)
        c = code(CLIENT)
        dust = c[c.index("local function impactDust"):c.index("local function impactCrack")]
        for s in (
            "local dustLift = tonumber(CONFIG.dustLift) or 0.08",
            "local dustDrift = math.clamp(finiteNumber(CONFIG.dustDrift, 0.18), 0, 0.5)",
            "CFrame = puff.CFrame + dir * (1.2 + dustDrift) + Vector3.new(0, 0.35, 0),",
        ):
            self.assertIn(s, dust)
        self.assertLess(dust.index("local dustLift = tonumber(CONFIG.dustLift) or 0.08"), dust.index("local dustDrift = math.clamp(finiteNumber(CONFIG.dustDrift, 0.18), 0, 0.5)"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
