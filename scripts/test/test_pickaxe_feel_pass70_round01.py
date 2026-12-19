"""Pickaxe feel pass 70 round 01: break adds lead follow (TEST ONLY)."""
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


class PickaxeFeelPass70Round01Test(unittest.TestCase):
    def test_round_01_slash_break_follow(self) -> None:
        j = code(JUICE)
        self.assertIn("slashBreakFollow = 0.015,", j)
        c = code(CLIENT)
        slash = c[c.index("local function slash"):c.index("local function sparks")]
        for s in (
            "local breakFollow = math.clamp(finiteNumber(CONFIG.slashBreakFollow, 0.015), 0, 0.03)",
            "leadFollow = leadFollow + (if leadFollow > 0 then breakFollow else 0)",
        ):
            self.assertIn(s, slash)
        self.assertLess(slash.index("local leadFollow = if leadOrder == 1 then math.clamp(finiteNumber(CONFIG.slashLeadFollow, 0.03), 0, 0.15) else 0"), slash.index("local breakFollow = math.clamp(finiteNumber(CONFIG.slashBreakFollow, 0.015), 0, 0.03)"))
        self.assertLess(slash.index("leadFollow = leadFollow + (if leadFollow > 0 then breakFollow else 0)"), slash.index("leadFollow = math.min(leadFollow, slashFollowMax)"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
