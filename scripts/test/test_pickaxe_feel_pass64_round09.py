"""Pickaxe feel pass 64 round 09: seam break dust returns to base dust (TEST ONLY)."""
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


class PickaxeFeelPass64Round09Test(unittest.TestCase):
    def test_round_09_seam_break_dust_calm(self) -> None:
        j = code(JUICE)
        self.assertIn("seamBreakDustCalm = 0.04,", j)
        c = code(CLIENT)
        fn = c[c.index("local function breakDust"):c.index("local function breakShade")]
        for s in (
            "if state.impactOreHit ~= true then",
            "local seamCalm = math.clamp(finiteNumber(CONFIG.seamBreakDustCalm, 0.04), 0, 0.2)",
            "dustColour = dustColour:Lerp(Color3.fromRGB(150, 138, 122), seamCalm)",
        ):
            self.assertIn(s, fn)
        self.assertLess(fn.index("dustColour = dustColour:Lerp(Color3.fromRGB(150, 138, 122), seamCalm)"), fn.index("for i = 1, count do"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
