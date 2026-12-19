"""Pickaxe feel pass 70 round 02: break adds tail follow (TEST ONLY)."""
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


class PickaxeFeelPass70Round02Test(unittest.TestCase):
    def test_round_02_slash_break_tail_follow(self) -> None:
        j = code(JUICE)
        self.assertIn("slashBreakTailFollow = 0.01,", j)
        c = code(CLIENT)
        slash = c[c.index("local function slash"):c.index("local function sparks")]
        for s in (
            "local breakTailFollow = math.clamp(finiteNumber(CONFIG.slashBreakTailFollow, 0.01), 0, 0.03)",
            "tailFollow = tailFollow + (if tailFollow > 0 then breakTailFollow else 0)",
        ):
            self.assertIn(s, slash)
        self.assertLess(slash.index("local tailFollow = if leadOrder == count - 2 and count >= 3 then math.clamp(finiteNumber(CONFIG.slashTailFollow, 0.02), 0, 0.12) else 0"), slash.index("local breakTailFollow = math.clamp(finiteNumber(CONFIG.slashBreakTailFollow, 0.01), 0, 0.03)"))
        self.assertLess(slash.index("tailFollow = tailFollow + (if tailFollow > 0 then breakTailFollow else 0)"), slash.index("tailFollow = math.min(tailFollow, tailFollowMax)"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
