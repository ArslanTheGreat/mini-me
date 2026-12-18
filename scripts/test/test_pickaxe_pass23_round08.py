"""Pass 23 round 8: PickaxeClient.tierNow rejects an infinite BETA_Pick."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass23Round08Test(unittest.TestCase):
    def test_round_08(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeClient.luau").read_text(encoding="utf-8"))
        sl = code[code.index('local function tierNow(): number'):code.index('local function studs(size: Vector3): string')]
        pos = 0
        at = sl.find('if t == math.huge then', pos)
        self.assertNotEqual(-1, at, 'if t == math.huge then')
        pos = at + 1
        at = sl.find('return 0', pos)
        self.assertNotEqual(-1, at, 'return 0')
        pos = at + 1
        at = sl.find('return math.clamp(math.floor(t), 1, PickaxeTiers.MAX_TIER)', pos)
        self.assertNotEqual(-1, at, 'return math.clamp(math.floor(t), 1, PickaxeTiers.MAX_TIER)')
        pos = at + 1

if __name__ == "__main__":
    unittest.main()
