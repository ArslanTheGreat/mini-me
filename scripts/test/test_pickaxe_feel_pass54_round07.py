"""Pickaxe feel pass 54 round 07: slash leading edge glints (TEST ONLY)."""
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


class PickaxeFeelPass54Round07Test(unittest.TestCase):
    def test_round_07_slash_lead_glint(self) -> None:
        self.assertIn("slashLeadGlow = 0.18,", code(JUICE))
        sl = code(CLIENT)
        sl = sl[sl.index("local function slash(at: Vector3, colour: Color3)"):sl.index("local function sparks(at: Vector3, colour: Color3)")]
        for s in (
            "local leadOrder = if sweep < 0 then count - i else i - 1",
            "local leadGlow = math.clamp(finiteNumber(CONFIG.slashLeadGlow, 0.18), 0, 0.4)",
            "local lead = if leadOrder == 0 then 1 else 0",
            "arc.Transparency = math.max(0.02, arc.Transparency - lead * leadGlow)",
            "local order = if sweep < 0 then count - i else i - 1",
            "local delay = order * stagger",
        ):
            self.assertIn(s, sl)
        self.assertLess(sl.index("local t = if count > 1 then (i - 1) / (count - 1) else 0.5"), sl.index("local lead = if leadOrder == 0 then 1 else 0"))
        self.assertLess(sl.index("arc.Transparency = math.max(0.02, arc.Transparency - lead * leadGlow)"), sl.index("local delay = order * stagger"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes(), "BETA and map PickaxeJuice must match")
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes(), "BETA and map PickaxeJuiceClient must match")


if __name__ == "__main__":
    unittest.main()
