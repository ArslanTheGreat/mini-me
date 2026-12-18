"""Pickaxe feel pass 61 round 08: the trailing slash tail stays a touch more visible while lingering (TEST ONLY)."""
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


class PickaxeFeelPass61Round08Test(unittest.TestCase):
    def test_round_08_slash_tail_glow(self) -> None:
        j = code(JUICE)
        self.assertIn("PickaxeJuice.FEEL_PASS_61 = 61", j)
        self.assertIn("slashTailGlow = 0.05,", j)
        c = code(CLIENT)
        slash = c[c.index("local function slash"):c.index("local function sparks")]
        for s in (
            "arc.Transparency = math.min(1, arc.Transparency + (tailAlpha - arc.Transparency) * (1 - t))",
            "local tailGlow = math.clamp(finiteNumber(CONFIG.slashTailGlow, 0.05), 0, 0.2)",
            "arc.Transparency = math.max(0.02, arc.Transparency - (1 - t) * tailGlow)",
        ):
            self.assertIn(s, slash)
        self.assertLess(slash.index("arc.Transparency = math.min(1, arc.Transparency + (tailAlpha - arc.Transparency) * (1 - t))"), slash.index("local tailGlow = math.clamp(finiteNumber(CONFIG.slashTailGlow, 0.05), 0, 0.2)"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
