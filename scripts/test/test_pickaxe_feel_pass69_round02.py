"""Pickaxe feel pass 69 round 02: caps tail follow (TEST ONLY)."""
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


class PickaxeFeelPass69Round02Test(unittest.TestCase):
    def test_round_02_slash_tail_follow_max(self) -> None:
        j = code(JUICE)
        self.assertIn("slashTailFollowMax = 0.03,", j)
        c = code(CLIENT)
        slash = c[c.index("local function slash"):c.index("local function sparks")]
        for s in (
            "local tailFollowMax = math.clamp(finiteNumber(CONFIG.slashTailFollowMax, 0.03), 0, 0.12)",
            "tailFollow = math.min(tailFollow, tailFollowMax)",
        ):
            self.assertIn(s, slash)
        self.assertLess(slash.index("local tailFollow = if leadOrder == count - 2 and count >= 3 then math.clamp(finiteNumber(CONFIG.slashTailFollow, 0.02), 0, 0.12) else 0"), slash.index("local tailFollowMax = math.clamp(finiteNumber(CONFIG.slashTailFollowMax, 0.03), 0, 0.12)"))
        self.assertLess(slash.index("tailFollow = math.min(tailFollow, tailFollowMax)"), slash.index("arc.CFrame = arc.CFrame - radial * tailFollow"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
