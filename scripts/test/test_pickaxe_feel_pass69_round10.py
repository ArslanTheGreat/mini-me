"""Pickaxe feel pass 69 round 10: break blow thinner tail (TEST ONLY)."""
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


class PickaxeFeelPass69Round10Test(unittest.TestCase):
    def test_round_10_slash_break_tail_thin(self) -> None:
        j = code(JUICE)
        self.assertIn("slashBreakTailThin = 0.06,", j)
        c = code(CLIENT)
        slash = c[c.index("local function slash"):c.index("local function sparks")]
        for s in (
            "local breakTailThin = math.clamp(finiteNumber(CONFIG.slashBreakTailThin, 0.06), 0, 0.2)",
            "tailThin = math.clamp(tailThin + breakTailThin, 0, 0.5)",
        ):
            self.assertIn(s, slash)
        self.assertLess(slash.index("local tailThin = math.clamp(finiteNumber(CONFIG.slashTailThin, 0.10), 0, 0.4)"), slash.index("local breakTailThin = math.clamp(finiteNumber(CONFIG.slashBreakTailThin, 0.06), 0, 0.2)"))
        self.assertLess(slash.index("tailThin = math.clamp(tailThin + breakTailThin, 0, 0.5)"), slash.index("arc.Size = Vector3.new(arc.Size.X, arc.Size.Y * (1 - (1 - t) * tailThin), arc.Size.Z)"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
