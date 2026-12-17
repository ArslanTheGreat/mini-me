"""Pass 9 round 9: MineLifeClient ignores a Pickup payload with no tier name."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass9Round09Test(unittest.TestCase):
    def test_pickup_requires_tier_name(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/MineLifeClient.luau").read_text(encoding="utf-8"))
        bind = code[code.index('local pickup = folder:WaitForChild("Pickup", 20)'):code.index('local swing = folder:WaitForChild("Swing", 20)')]
        self.assertIn('if typeof(rank) ~= "Color3" then', bind)
        self.assertIn('if type(tier) ~= "string" or tier == "" then', bind)
        self.assertLess(bind.index('if type(tier) ~= "string" or tier == "" then'), bind.index('print("[Mining] picked up the "'))
        self.assertLess(bind.index('if type(tier) ~= "string" or tier == "" then'), bind.index("showPickupHint(rank)"))


if __name__ == "__main__":
    unittest.main()
