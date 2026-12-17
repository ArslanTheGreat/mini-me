"""Pass 21 round 16: MineLife sanitizes the Mine_Swings counter before incrementing."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass21Round16Test(unittest.TestCase):
    def test_mine_swings_counter_finite(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/MineLife.luau").read_text(encoding="utf-8"))
        fn = code[code.index("swing.OnServerEvent:Connect(function(player, dir)"):code.index("function buildCreature(kind: string, tierId: string)")]
        read = 'local swings = tonumber(player:GetAttribute("Mine_Swings"))'
        guard = "if not swings or swings ~= swings or swings < 0 or math.abs(swings) == math.huge then"
        inc = 'player:SetAttribute("Mine_Swings", math.floor(swings) + 1)'
        for line in (read, guard, inc):
            self.assertIn(line, fn)
        self.assertLess(fn.index(read), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(inc))
        self.assertIn("swings = 0", fn[fn.index(guard):fn.index(inc)])
        self.assertLess(fn.index("swingAt[player] = now"), fn.index(read))
        self.assertLess(fn.index(inc), fn.index("hitCreature"))

if __name__ == "__main__":
    unittest.main()
