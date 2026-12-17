"""Pass 14 round 17: MineLifeClient swing refuses non-number and infinite Health."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass14Round17Test(unittest.TestCase):
    def test_swing_refuses_invalid_health(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/MineLifeClient.luau").read_text(encoding="utf-8"))
        swing = code[code.index("local function swing()"):code.index("local patternConn = nil")]
        guard = "if type(hum.Health) ~= \"number\" or hum.Health == math.huge or hum.Health == -math.huge then"
        self.assertIn(guard, swing)
        self.assertIn("return", swing[swing.index(guard):])
        self.assertLess(swing.index(guard), swing.index("if hum.Sit == true or hum.PlatformStand == true then"))
        self.assertLess(swing.index(guard), swing.index("local action, stage = PickaxeClip.patternTap(pattern)"))


if __name__ == "__main__":
    unittest.main()
