"""Pass 6 round 6: MineLifeClient.popFlash ignores a malformed rank payload."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass6Round06Test(unittest.TestCase):
    def test_pop_flash_guards_rank(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "MineLifeClient.luau").read_text(encoding="utf-8"))
        pop = code[code.index("local function popFlash(at, rank)"):code.index("local mineRemoteConnections = {}")]
        self.assertIn('if typeof(rank) ~= "Color3" then', pop)
        self.assertLess(pop.index('typeof(rank) ~= "Color3"'), pop.index("local made = ensureCorePool()"))


if __name__ == "__main__":
    unittest.main()
