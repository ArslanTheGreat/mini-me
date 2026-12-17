"""Pass 9 round 11: PickaxeClient.tierNow floors and clamps to the ladder tier."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass9Round11Test(unittest.TestCase):
    def test_tier_now_floors_and_clamps(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function tierNow(): number"):code.index("local function studs(size: Vector3): string")]
        self.assertIn('if type(t) ~= "number" or not (t >= 1) then', fn)
        self.assertIn("return math.clamp(math.floor(t), 1, PickaxeTiers.MAX_TIER)", fn)
        self.assertNotIn("\treturn t\n", fn)


if __name__ == "__main__":
    unittest.main()
