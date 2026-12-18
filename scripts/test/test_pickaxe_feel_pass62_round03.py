"""Pickaxe feel pass 62 round 03: break dust tints toward the hit colour (TEST ONLY)."""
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


class PickaxeFeelPass62Round03Test(unittest.TestCase):
    def test_round_03_break_dust_tint(self) -> None:
        j = code(JUICE)
        self.assertIn("breakDustTint = 0.18,", j)
        c = code(CLIENT)
        fn = c[c.index("local function breakDust"):c.index("local function breakShade")]
        for s in (
            "local function breakDust(at: Vector3, colour: Color3)",
            "local tint = math.clamp(finiteNumber(CONFIG.breakDustTint, 0.18), 0, 0.5)",
            "if typeof(colour) == \"Color3\" then",
            "dustColour = dustColour:Lerp(colour, tint)",
        ):
            self.assertIn(s, fn)
        self.assertLess(fn.index("local tint = math.clamp(finiteNumber(CONFIG.breakDustTint, 0.18), 0, 0.5)"), fn.index("for i = 1, count do"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
