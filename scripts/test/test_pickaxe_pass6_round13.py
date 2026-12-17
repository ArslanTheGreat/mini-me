"""Pass 6 round 13: MineLife.healthOf sanitizes a NaN health attribute."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass6Round13Test(unittest.TestCase):
    def test_health_of_sanitizes_nan(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "MineLife.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function healthOf(player: Player): number"):code.index("local function hurt(player: Player, amount: number, from: Vector3)")]
        self.assertIn('if type(h) == "number" and h == h then', fn)
        self.assertIn("return MAX_HEALTH", fn)


if __name__ == "__main__":
    unittest.main()
