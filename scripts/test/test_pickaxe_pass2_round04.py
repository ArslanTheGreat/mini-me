"""Pass 2 round 4: a delayed CorePop retry is cancelled by death or respawn."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
JUICE = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "PickaxeJuiceClient.luau"


def strip_comments(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass2Round04Test(unittest.TestCase):
    def test_core_pop_retry_carries_life_token(self) -> None:
        code = strip_comments(JUICE.read_text(encoding="utf-8"))
        self.assertIn("local corePopToken = 0", code)
        cb = code[code.index("clearBanner = function()"):code.index("local function showBannerNow(text: string)")]
        self.assertIn("corePopToken += 1", cb)
        pop = code[code.index("local function onCorePop(at, _rank)"):code.index("local remotes = ReplicatedStorage")]
        self.assertIn("local token = corePopToken", pop)
        retry = pop[pop.index("task.delay(0.2, function()"):]
        self.assertIn("if token ~= corePopToken then", retry)
        self.assertLess(retry.index("if token ~= corePopToken then"), retry.index("local late = coreNear(at)"))


if __name__ == "__main__":
    unittest.main()
