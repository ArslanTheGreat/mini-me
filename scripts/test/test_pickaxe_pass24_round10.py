"""Pass 24 round 10: PhysicalMining.spawnCore sanitizes coreCutSeconds HoldDuration."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass24Round10Test(unittest.TestCase):
    def test_core_cut_seconds_must_be_finite(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        sl = code[code.index('local cutPrompt = Instance.new("ProximityPrompt")'):code.index('local takePrompt = Instance.new("ProximityPrompt")')]
        read = "local coreCutSeconds = tonumber(Config.coreCutSeconds) or 2.0"
        guard = "if coreCutSeconds ~= coreCutSeconds or coreCutSeconds < 0 or math.abs(coreCutSeconds) == math.huge then"
        fallback = "coreCutSeconds = 2.0"
        hold = "cutPrompt.HoldDuration = coreCutSeconds"
        for line in (read, guard, fallback, hold):
            self.assertIn(line, sl)
        self.assertLess(sl.index(read), sl.index(guard))
        self.assertLess(sl.index(guard), sl.index(hold))
        self.assertIn(fallback, sl[sl.index(guard):sl.index(hold)])
        self.assertNotIn("cutPrompt.HoldDuration = Config.coreCutSeconds or 2.0", sl)


if __name__ == "__main__":
    unittest.main()
