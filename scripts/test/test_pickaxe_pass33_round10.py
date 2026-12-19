"""Pass 33 round 10: MineLife Swing listener refuses a non-number Health body.

New in pass 33: pass 4 round 2 and pass 23 round 11 only checked numeric Health; a string or table Health passed the dead checks."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass33Round10Test(unittest.TestCase):
    def test_round_10_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/MineLife.luau").read_text(encoding="utf-8"))
        fn = code[code.index("swing.OnServerEvent:Connect(function(player, dir)"):code.index("function buildCreature")]
        guard = 'if bodyHum and type(bodyHum.Health) ~= "number" then'
        self.assertIn(guard, fn)
        self.assertIn("dead body swing refused", fn[fn.index(guard):])
        self.assertLess(fn.index(guard), fn.index("if now - (swingAt[player] or -1)"))


if __name__ == "__main__":
    unittest.main()
