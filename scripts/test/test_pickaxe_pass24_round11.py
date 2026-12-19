"""Pass 24 round 11: PhysicalMining.spawnCore sanitizes revealSeconds and coreSeconds."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass24Round11Test(unittest.TestCase):
    def test_core_timer_seconds_must_be_finite(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function spawnCore"):code.index("function PhysicalMining.looseCore")]
        glow = "local glowSeconds = tonumber(Config.revealSeconds) or 6"
        glow_guard = "if glowSeconds ~= glowSeconds or glowSeconds <= 0 or glowSeconds > 3600 or math.abs(glowSeconds) == math.huge then"
        glow_set = "glowSeconds = 6"
        core = "local coreSeconds = tonumber(Config.coreSeconds) or 60"
        core_guard = "if coreSeconds ~= coreSeconds or coreSeconds <= 0 or coreSeconds > 86400 or math.abs(coreSeconds) == math.huge then"
        core_set = "coreSeconds = 60"
        delay = "task.delay(coreSeconds, function()"
        gone = 'print(string.format("[Mining] loose core gone after %d s", coreSeconds))'
        for line in (glow, glow_guard, glow_set, core, core_guard, core_set, delay, gone):
            self.assertIn(line, fn)
        self.assertLess(fn.index(glow), fn.index(glow_guard))
        self.assertLess(fn.index(glow_guard), fn.index("cutPrompt.Enabled = false"))
        self.assertLess(fn.index(core), fn.index(core_guard))
        self.assertLess(fn.index(core_guard), fn.index(delay))
        self.assertIn(core_set, fn[fn.index(core_guard):fn.index(delay)])
        self.assertNotIn("local glowSeconds = Config.revealSeconds or 6", fn)
        self.assertNotIn("task.delay(Config.coreSeconds or 60", fn)
        self.assertNotIn(', Config.coreSeconds or 60))', fn)


if __name__ == "__main__":
    unittest.main()
