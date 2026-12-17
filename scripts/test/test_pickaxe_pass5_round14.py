"""Pass 5 round 14: PhysicalMining.popCore ignores a non-RemoteEvent CorePop child."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass5Round14Test(unittest.TestCase):
    def test_popcore_guards_corepop_remote(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "PhysicalMining.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function popCore(seam: Model, player: Player, tier: string)"):code.index("function PhysicalMining.looseCore")]
        self.assertIn('if pop and not pop:IsA("RemoteEvent") then', fn)
        self.assertIn("pop = nil", fn)
        self.assertLess(fn.index('if pop and not pop:IsA("RemoteEvent") then'), fn.index("pop:FireAllClients"))


if __name__ == "__main__":
    unittest.main()
