"""Pass 18 round 12: MineLife.playerHit refuses a non-finite or non-number Health player."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass18Round12Test(unittest.TestCase):
    def test_player_hit_rejects_invalid_health(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/MineLife.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function MineLife.playerHit(player: Player, model: Model, amount: number?)"):code.index("function MineLife.report()")]
        old = 'if ch and (not hum or (type(hum.Health) == "number" and hum.Health <= 0)) then'
        guard = "if ch and hum and (type(hum.Health) ~= \"number\" or hum.Health ~= hum.Health or math.abs(hum.Health) == math.huge) then"
        self.assertIn(old, fn)
        self.assertIn(guard, fn)
        self.assertLess(fn.index(old), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index("for i, c in ipairs(alive) do"))
        block = fn[fn.index(guard):fn.index("for i, c in ipairs(alive) do")]
        self.assertIn('return false, "dead player"', block)


if __name__ == "__main__":
    unittest.main()
