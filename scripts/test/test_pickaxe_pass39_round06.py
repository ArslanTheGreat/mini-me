"""Pass 39 round 6: MineLife Swing listener refuses a non-number Mine_Swings attribute.

New in pass 39: the counter was sanitized after tonumber; a raw table or boolean still errored inside tonumber.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass39Round06Test(unittest.TestCase):
    def test_round_06_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/MineLife.luau").read_text(encoding="utf-8"))
        fn = code[code.index("swing.OnServerEvent:Connect(function(player, dir)"):code.index("function buildCreature(kind: string, tierId: string)")]
        raw = 'local rawSwings = player:GetAttribute("Mine_Swings")'
        guard = 'if type(rawSwings) ~= "number" and type(rawSwings) ~= "string" then'
        clear = 'player:SetAttribute("Mine_Swings", nil)'
        read = 'local swings = tonumber(player:GetAttribute("Mine_Swings"))'
        for line in (raw, guard, clear, read):
            self.assertIn(line, fn)
        self.assertLess(fn.index("swingAt[player] = now"), fn.index(raw))
        self.assertLess(fn.index(raw), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(clear))
        self.assertLess(fn.index(clear), fn.index(read))


if __name__ == "__main__":
    unittest.main()
