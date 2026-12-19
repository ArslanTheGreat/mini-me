"""Pickaxe feel pass 68 round 02: slash lead follow keeps arc connected (TEST ONLY)."""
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


class PickaxeFeelPass68Round02Test(unittest.TestCase):
    def test_round_02_slash_lead_follow(self) -> None:
        j = code(JUICE)
        self.assertIn("slashLeadFollow = 0.03,", j)
        c = code(CLIENT)
        slash = c[c.index("local function slash"):c.index("local function sparks")]
        for s in (
            "local leadFollow = if leadOrder == 1 then math.clamp(finiteNumber(CONFIG.slashLeadFollow, 0.03), 0, 0.15) else 0",
            "arc.CFrame = arc.CFrame + radial * leadFollow",
        ):
            self.assertIn(s, slash)
        self.assertLess(slash.index("local lead = if leadOrder == 0 then 1 else 0"), slash.index("local leadFollow = if leadOrder == 1 then math.clamp(finiteNumber(CONFIG.slashLeadFollow, 0.03), 0, 0.15) else 0"))
        self.assertLess(slash.index("arc.CFrame = arc.CFrame + radial * (lead * leadReach)"), slash.index("arc.CFrame = arc.CFrame + radial * leadFollow"))
        self.assertLess(slash.index("arc.CFrame = arc.CFrame + radial * leadFollow"), slash.index("local tailDraw"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
