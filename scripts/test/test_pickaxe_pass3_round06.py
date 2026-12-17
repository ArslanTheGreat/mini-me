"""Pass 3 round 6: CorePop banner lookup retries a bounded number of frames."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass3Round06Test(unittest.TestCase):
    def test_core_pop_retry_is_bounded(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        self.assertIn("local POP_RETRY_LIMIT = 5", code)
        self.assertIn("local popAttempts = {}", code)
        self.assertIn("local function onCorePop(at, _rank)", code)
        cb = code[code.index("clearBanner = function()"):code.index("local function showBannerNow(text: string)")]
        self.assertIn("table.clear(popAttempts)", cb)
        pop = code[code.index("local function onCorePop(at, _rank)"):code.index("local remotes = ReplicatedStorage")]
        self.assertIn("local tries = (popAttempts[token] or 0) + 1", pop)
        self.assertIn("popAttempts[token] = tries", pop)
        self.assertIn("if tries >= POP_RETRY_LIMIT then", pop)
        self.assertIn("if late or tries < POP_RETRY_LIMIT then", pop)
        self.assertLess(pop.index("if tries >= POP_RETRY_LIMIT then"), pop.index("task.delay(0.2, function()"))


if __name__ == "__main__":
    unittest.main()
