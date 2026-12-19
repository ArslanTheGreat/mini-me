"""Pickaxe feel pass 68 round 03: slash tail follow keeps arc connected (TEST ONLY)."""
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


class PickaxeFeelPass68Round03Test(unittest.TestCase):
    def test_round_03_slash_tail_follow(self) -> None:
        j = code(JUICE)
        self.assertIn("slashTailFollow = 0.02,", j)
        c = code(CLIENT)
        slash = c[c.index("local function slash"):c.index("local function sparks")]
        for s in (
            "local tailFollow = if leadOrder == count - 2 and count >= 3 then math.clamp(finiteNumber(CONFIG.slashTailFollow, 0.02), 0, 0.12) else 0",
            "arc.CFrame = arc.CFrame - radial * tailFollow",
        ):
            self.assertIn(s, slash)
        self.assertLess(slash.index("local tailDraw"), slash.index("local tailFollow = if leadOrder == count - 2 and count >= 3 then math.clamp(finiteNumber(CONFIG.slashTailFollow, 0.02), 0, 0.12) else 0"))
        self.assertLess(slash.index("arc.CFrame = arc.CFrame - radial * ((1 - t) * tailDraw)"), slash.index("arc.CFrame = arc.CFrame - radial * tailFollow"))
        self.assertLess(slash.index("arc.CFrame = arc.CFrame - radial * tailFollow"), slash.index("local tailLift"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
