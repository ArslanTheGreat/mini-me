"""Pass 7 round 17: MineLifeClient.ensureCorePool rebuilds when a pooled slot part is missing."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass7Round17Test(unittest.TestCase):
    def test_core_pool_rebuilds_missing_slot(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "MineLifeClient.luau").read_text(encoding="utf-8"))
        self.assertIn("local function corePoolIntact(): boolean", code)
        self.assertIn("if corePool and folder == corePool.folder and corePoolIntact() then", code)
        self.assertLess(code.index("local function corePoolIntact(): boolean"), code.index("if corePool and folder == corePool.folder and corePoolIntact() then"))


if __name__ == "__main__":
    unittest.main()
