"""Pickaxe feel pass 62 round 02: break dust uses its own pool (TEST ONLY)."""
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


class PickaxeFeelPass62Round02Test(unittest.TestCase):
    def test_round_02_break_dust_own_pool(self) -> None:
        c = code(CLIENT)
        fn = c[c.index("local function breakDust"):c.index("local function breakShade")]
        for s in (
            "if not made.breakDust or #made.breakDust == 0 then",
            "local count = math.clamp(math.floor(finiteNumber(CONFIG.breakDustCount, 4)), 1, #made.breakDust)",
            "local slot = made.breakDust[i]",
            "slot.token += 1",
        ):
            self.assertIn(s, fn)
        self.assertNotIn("made.dust", fn)
        self.assertLess(fn.index("local slot = made.breakDust[i]"), fn.index("slot.token += 1"))
        impact = c[c.index("local function onImpact"):c.index("local function bindTool")]
        self.assertIn('runFx("dust", impactDust, at, colour)', impact)
        self.assertIn('runFx("break dust", breakDust, at, colour)', impact)
        self.assertLess(impact.index('runFx("dust", impactDust, at, colour)'), impact.index('if breaking == true then', impact.index('runFx("dust", impactDust, at, colour)')))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
