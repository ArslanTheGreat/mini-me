"""Pass 18 round 13: MineLife.healthOf falls back to full health on an infinite Mine_Health."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass18Round13Test(unittest.TestCase):
    def test_health_of_rejects_infinite_health(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/MineLife.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function healthOf(player: Player): number"):code.index("local function hurt(player: Player, amount: number, from: Vector3)")]
        old = 'if type(h) == "number" and h == h then'
        guard = "if math.abs(h) == math.huge then"
        self.assertIn(old, fn)
        self.assertIn(guard, fn)
        self.assertLess(fn.index(old), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index("\t\treturn h"))
        block = fn[fn.index(guard):fn.index("\t\treturn h")]
        self.assertIn("return MAX_HEALTH", block)
        self.assertIn("return MAX_HEALTH", fn[fn.index("\t\treturn h"):])


if __name__ == "__main__":
    unittest.main()
