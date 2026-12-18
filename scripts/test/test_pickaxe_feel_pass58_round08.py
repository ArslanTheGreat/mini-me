"""Pickaxe feel pass 58 round 08: the trailing slash segments taper thinner as they linger (TEST ONLY)."""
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


class PickaxeFeelPass58Round08Test(unittest.TestCase):
    def test_round_08_slash_tail_thin(self) -> None:
        j = code(JUICE)
        self.assertIn("PickaxeJuice.FEEL_PASS_58 = 58", j)
        self.assertIn("slashTailThin = 0.10,", j)
        c = code(CLIENT)
        slash = c[c.index("local function slash"):c.index("local function sparks")]
        for s in (
            "arc.Size = Vector3.new(arc.Size.X, arc.Size.Y * (1 + lead * tipFlare), arc.Size.Z)",
            "local tailThin = math.clamp(finiteNumber(CONFIG.slashTailThin, 0.10), 0, 0.4)",
            "arc.Size = Vector3.new(arc.Size.X, arc.Size.Y * (1 - (1 - t) * tailThin), arc.Size.Z)",
        ):
            self.assertIn(s, slash)
        self.assertLess(slash.index("arc.Size = Vector3.new(arc.Size.X, arc.Size.Y * (1 + lead * tipFlare), arc.Size.Z)"), slash.index("local tailThin = math.clamp(finiteNumber(CONFIG.slashTailThin, 0.10), 0, 0.4)"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
