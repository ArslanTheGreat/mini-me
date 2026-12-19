"""Pass 24 round 2: MineLifeClient Pickup rejects a non-finite rank colour."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass24Round02Test(unittest.TestCase):
    def test_pickup_rank_channels_must_be_finite(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/MineLifeClient.luau").read_text(encoding="utf-8"))
        bind = code[code.index('local pickup = folder:WaitForChild("Pickup", 20)'):code.index('local swing = folder:WaitForChild("Swing", 20)')]
        kind = 'if typeof(rank) ~= "Color3" then'
        guard = "if rank.R ~= rank.R or rank.G ~= rank.G or rank.B ~= rank.B"
        guard2 = "or math.abs(rank.R) == math.huge or math.abs(rank.G) == math.huge or math.abs(rank.B) == math.huge then"
        tier = 'if type(tier) ~= "string" or tier == "" then'
        for line in (kind, guard, guard2, tier):
            self.assertIn(line, bind)
        self.assertLess(bind.index(kind), bind.index(guard))
        self.assertLess(bind.index(guard2), bind.index(tier))
        self.assertLess(bind.index(guard2), bind.index("showPickupHint(rank)"))


if __name__ == "__main__":
    unittest.main()
