"""Pass 20 round 6: MineLife.healthOf falls back on an infinite Mine_Health attribute."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass20Round06Test(unittest.TestCase):
    def test_health_of_rejects_infinite(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/MineLife.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function healthOf(player: Player): number"):code.index("local function hurt(player: Player, amount: number, from: Vector3)")]
        self.assertIn('if type(h) == "number" and h == h then', fn)
        self.assertIn("if math.abs(h) ~= math.huge then", fn)
        self.assertIn("return h", fn)
        self.assertIn("return MAX_HEALTH", fn)
        self.assertLess(fn.index('if type(h) == "number" and h == h then'), fn.index("if math.abs(h) ~= math.huge then"))
        self.assertLess(fn.index("if math.abs(h) ~= math.huge then"), fn.index("return h"))
        self.assertNotIn("if type(h) == \"number\" and h == h then\n\t\treturn h", fn)


if __name__ == "__main__":
    unittest.main()
