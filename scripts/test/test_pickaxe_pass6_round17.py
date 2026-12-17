"""Pass 6 round 17: PickaxeJuiceClient.ensurePool rebuilds when a pooled part is missing."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass6Round17Test(unittest.TestCase):
    def test_juice_pool_rebuilds_missing_parts(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        self.assertIn("local function poolIntact(): boolean", code)
        self.assertIn("if hitPool and hitPool.folder == folder and poolIntact() then", code)
        self.assertLess(code.index("local function poolIntact(): boolean"), code.index("if hitPool and hitPool.folder == folder and poolIntact() then"))


if __name__ == "__main__":
    unittest.main()
