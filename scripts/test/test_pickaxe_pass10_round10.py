"""Pass 10 round 10: MineLifeClient contact callback stops a mid-swing seated or ragdolled blow."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass10Round10Test(unittest.TestCase):
    def test_contact_rejects_seated_or_ragdolled(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/MineLifeClient.luau").read_text(encoding="utf-8"))
        start = code[code.index("local function startStrike(stage: number)"):code.index("local function swingGap(): number")]
        cb = start[start.index("swingArm(function()"):]
        guard = "if liveHum.Sit == true or liveHum.PlatformStand == true then"
        nan_dead = 'if type(liveHum.Health) == "number" and not (liveHum.Health > 0) then'
        self.assertIn(guard, cb)
        self.assertIn(nan_dead, cb)
        self.assertLess(cb.index(nan_dead), cb.index(guard))
        self.assertLess(cb.index(guard), cb.index("sent = true"))
        self.assertIn("return", cb[cb.index(guard):cb.index("sent = true")])


if __name__ == "__main__":
    unittest.main()
