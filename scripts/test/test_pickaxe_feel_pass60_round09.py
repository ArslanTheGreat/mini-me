"""Pickaxe feel pass 60 round 09: a weak-spot shine appears on a seam partway through mining (TEST ONLY)."""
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


class PickaxeFeelPass60Round09Test(unittest.TestCase):
    def test_round_09_weak_spot_shine(self) -> None:
        j = code(JUICE)
        self.assertIn("PickaxeJuice.FEEL_PASS_60 = 60", j)
        for s in ("weakSpot = true,", "weakSpotHits = 2,", "weakSpotSeconds = 0.55,", "weakSpotSize = 0.34,"):
            self.assertIn(s, j)
        c = code(CLIENT)
        pool = c[c.index("local function ensurePool"):c.index("\nensurePool()")]
        for s in (
            'weak.Name = "HG_HitWeakSpot"',
            "local weakSlot = { part = nil, token = 0, tween = nil }",
            "table.insert(made.weakSpots, weakSlot)",
        ):
            self.assertIn(s, pool)
        self.assertIn("local seamHits = setmetatable({}, { __mode = \"k\" })", c)
        fn = c[c.index("local function weakSpot"):c.index("local function breakDust")]
        for s in (
            'if type(CONFIG.weakSpotHits) ~= "number" and type(CONFIG.weakSpotHits) ~= "string" then',
            "local needHits = math.clamp(math.floor(finiteNumber(CONFIG.weakSpotHits, 2)), 1, 6)",
            "local count = (seamHits[seam] or 0) + 1",
            "if count < needHits then",
            "part.Transparency = 0.05",
        ):
            self.assertIn(s, fn)
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
