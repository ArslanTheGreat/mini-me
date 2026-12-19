"""Pickaxe feel pass 68 round 09: break blow reaches lead tip (TEST ONLY)."""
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


class PickaxeFeelPass68Round09Test(unittest.TestCase):
    def test_round_09_slash_break_lead(self) -> None:
        j = code(JUICE)
        self.assertIn("slashBreakLead = 0.03,", j)
        c = code(CLIENT)
        slash = c[c.index("local function slash"):c.index("local function sparks")]
        for s in (
            "local breakLead = math.clamp(finiteNumber(CONFIG.slashBreakLead, 0.03), 0, 0.15)",
            "leadReach = math.clamp(leadReach + breakLead, 0, 0.25)",
        ):
            self.assertIn(s, slash)
        self.assertLess(slash.index("local leadReach = math.clamp(finiteNumber(CONFIG.slashLeadReach, 0.06), 0, 0.2)"), slash.index("local breakLead = math.clamp(finiteNumber(CONFIG.slashBreakLead, 0.03), 0, 0.15)"))
        self.assertLess(slash.index("leadReach = math.clamp(leadReach + breakLead, 0, 0.25)"), slash.index("arc.CFrame = arc.CFrame + radial * (lead * leadReach)"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
