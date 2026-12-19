"""Pass 39 round 2: MineLife.hurt refuses a non-Instance player.

New in pass 39: kills/knockback already guarded root, origin and from; the player read itself was not guarded.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass39Round02Test(unittest.TestCase):
    def test_round_02_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/MineLife.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function hurt(player: Player, amount: number, from: Vector3)"):code.index("local function resetVitals(player: Player)")]
        guard = 'if typeof(player) ~= "Instance" then'
        read = "local ch = player.Character"
        self.assertIn(guard, fn)
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(read))
        self.assertIn("return", fn[fn.index(guard):fn.index(read)])


if __name__ == "__main__":
    unittest.main()
