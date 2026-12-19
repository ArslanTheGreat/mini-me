"""Pickaxe feel pass 69 round 09: break blow longer lead (TEST ONLY)."""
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


class PickaxeFeelPass69Round09Test(unittest.TestCase):
    def test_round_09_slash_break_lead_flare(self) -> None:
        j = code(JUICE)
        self.assertIn("slashBreakLeadFlare = 0.08,", j)
        c = code(CLIENT)
        slash = c[c.index("local function slash"):c.index("local function sparks")]
        for s in (
            "local breakLeadFlare = math.clamp(finiteNumber(CONFIG.slashBreakLeadFlare, 0.08), 0, 0.25)",
            "arc.Size = Vector3.new(arc.Size.X * (1 + lead * breakLeadFlare), arc.Size.Y, arc.Size.Z)",
        ):
            self.assertIn(s, slash)
        self.assertLess(slash.index("arc.Size = Vector3.new(arc.Size.X * (1 + lead * tipGrow), arc.Size.Y, arc.Size.Z)"), slash.index("local breakLeadFlare = math.clamp(finiteNumber(CONFIG.slashBreakLeadFlare, 0.08), 0, 0.25)"))
        self.assertLess(slash.index("arc.Size = Vector3.new(arc.Size.X * (1 + lead * breakLeadFlare), arc.Size.Y, arc.Size.Z)"), slash.index("local tipFlare = math.clamp(finiteNumber(CONFIG.slashTipFlare, 0.12), 0, 0.4)"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
