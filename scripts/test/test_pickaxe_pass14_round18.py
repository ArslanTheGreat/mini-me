"""Pass 14 round 18: MineLifeClient contact refuses non-number and infinite Health."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass14Round18Test(unittest.TestCase):
    def test_contact_refuses_invalid_health(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/MineLifeClient.luau").read_text(encoding="utf-8"))
        start = code[code.index("local function startStrike(stage: number)"):code.index("local function swingGap(): number")]
        cb = start[start.index("swingArm(function()"):]
        old = 'if live ~= ch or not liveHum or (type(liveHum.Health) == "number" and liveHum.Health <= 0) then'
        guard = "if type(liveHum.Health) ~= \"number\" or liveHum.Health == math.huge or liveHum.Health == -math.huge then"
        self.assertIn(guard, cb)
        self.assertIn("return", cb[cb.index(guard):])
        self.assertLess(cb.index(old), cb.index(guard))
        self.assertLess(cb.index(guard), cb.index("sent = true"))


if __name__ == "__main__":
    unittest.main()
