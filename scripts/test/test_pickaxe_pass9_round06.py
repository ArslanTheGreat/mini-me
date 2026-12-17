"""Pass 9 round 6: MineLifeClient contact callback rejects NaN health before sending the blow."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass9Round06Test(unittest.TestCase):
    def test_contact_rejects_nan_health(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/MineLifeClient.luau").read_text(encoding="utf-8"))
        start = code[code.index("local function startStrike(stage: number)"):code.index("local function swingGap(): number")]
        cb = start[start.index("swingArm(function()"):]
        old = 'if live ~= ch or not liveHum or (type(liveHum.Health) == "number" and liveHum.Health <= 0) then'
        new = 'if type(liveHum.Health) == "number" and not (liveHum.Health > 0) then'
        self.assertIn(old, cb)
        self.assertIn(new, cb)
        self.assertLess(cb.index(old), cb.index(new))
        self.assertLess(cb.index(new), cb.index("sent = true"))


if __name__ == "__main__":
    unittest.main()
