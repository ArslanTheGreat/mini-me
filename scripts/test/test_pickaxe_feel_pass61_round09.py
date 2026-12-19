"""Pickaxe feel pass 61 round 09: the weak-spot shine grows a little on each later seam hit (TEST ONLY)."""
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


class PickaxeFeelPass61Round09Test(unittest.TestCase):
    def test_round_09_weak_spot_grow(self) -> None:
        j = code(JUICE)
        self.assertIn("weakSpotGrow = 0.05,", j)
        c = code(CLIENT)
        fn = c[c.index("local function weakSpot"):c.index("local function breakDust")]
        for s in (
            "local grow = 1 + math.min(math.max(count - needHits, 0), 4) * math.clamp(finiteNumber(CONFIG.weakSpotGrow, 0.05), 0, 0.2)",
            "part.Size = Vector3.new(size * 0.65 * grow, size * 0.65 * grow, size * 0.65 * grow)",
            "Size = Vector3.new(size * 1.35 * grow, size * 1.35 * grow, size * 1.35 * grow),",
        ):
            self.assertIn(s, fn)
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
