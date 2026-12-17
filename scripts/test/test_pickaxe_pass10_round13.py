"""Pass 10 round 13: PickaxeJuiceClient onCorePop does not share one retry chain across concurrent drops."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass10Round13Test(unittest.TestCase):
    def test_core_pop_pending_dedupe(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        clear = code[code.index("clearBanner = function()"):code.index("local function showBannerNow(text: string)")]
        pop = code[code.index("local function onCorePop(at, _rank)"):code.index("local remotes = ReplicatedStorage")]
        self.assertIn("local pendingCorePops = {}", code)
        self.assertIn("table.clear(pendingCorePops)", clear)
        key_line = 'local pendingKey = tostring(at.X) .. "," .. tostring(at.Y) .. "," .. tostring(at.Z)'
        self.assertIn(key_line, pop)
        self.assertIn("if pendingCorePops[pendingKey] then", pop)
        self.assertLess(pop.index("if pendingCorePops[pendingKey] then"), pop.index("local token = corePopToken"))
        self.assertIn("pendingCorePops[pendingKey] = true", pop)
        self.assertLess(pop.index("pendingCorePops[pendingKey] = true"), pop.index("task.delay(0.2, function()"))
        self.assertGreaterEqual(pop.count("pendingCorePops[pendingKey] = nil"), 3)
        self.assertIn("if late or tries < POP_RETRY_LIMIT then", pop)
        self.assertLess(pop.index("if pendingCorePops[pendingKey] then"), pop.index("local tries = (popAttempts[token] or 0) + 1"))


if __name__ == "__main__":
    unittest.main()
