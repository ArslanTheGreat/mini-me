"""Pass 2 round 7: ToolUse only starts the pickaxe cooldown when PhysicalMining.strike lands."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TOOLUSE = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "ToolUse.luau"


class PickaxePass2Round07Test(unittest.TestCase):
    def test_pickaxe_job_returns_strike_result(self) -> None:
        code = TOOLUSE.read_text(encoding="utf-8")
        job = code[code.index("pickaxe = function(player, _tool)"):code.index("\n}\n\nlocal function onUse")]
        self.assertIn("local result = false", job)
        self.assertIn("result = PhysicalMining.strike(player, nil) == true", job)
        self.assertIn("if not result then", job)
        self.assertGreaterEqual(job.count("return false"), 2)
        self.assertIn("return true", job)
        self.assertIn("if job(player, tool) then\n\t\tmine[id] = now", code)


if __name__ == "__main__":
    unittest.main()
