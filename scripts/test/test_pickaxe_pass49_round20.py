"""Pass 49 round 20: guard against malformed pickaxe state or data."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass49Round20Test(unittest.TestCase):
    def test_round_20(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PhysicalMining.looseCore(player: Player, tier: string?)"):code.index("local function seamFolders(): { any }", code.index("function PhysicalMining.looseCore(player: Player, tier: string?)"))]
        guard = 'if not core or typeof(core) ~= "Instance" then'
        read = 'return true, core.Name'
        self.assertIn(guard, fn)
        self.assertIn('return false, "no core"', fn[fn.index(guard):fn.index(read)])
        self.assertLess(fn.index('local core = spawnCore(at, player, if type(tier) == "string" then tier else "timber")'), fn.index(read))
        self.assertLess(fn.index(guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
