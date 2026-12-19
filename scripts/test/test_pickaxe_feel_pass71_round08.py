"""Pickaxe feel pass 71 round 08: stage slash lift shift (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
JUICE = ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau"
JUICE_MAP = ROOT / "projects/hidden-gems/Shared/PickaxeJuice.luau"
CLIENT = ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau"
CLIENT_MAP = ROOT / "projects/hidden-gems/Client/PickaxeJuiceClient.luau"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class PickaxeFeelPass71Round08Test(unittest.TestCase):
    def test_round_08_swing_lift_stage(self) -> None:
        j = code(JUICE)
        self.assertIn("swingSlashLiftStage = 0.03,", j)
        c = code(CLIENT)
        fn = c[c.index("local function pickaxeHeadPoint"):]
        for s in (
            "local swingLiftStage = math.clamp(finiteNumber(CONFIG.swingSlashLiftStage, 0.03), 0, 0.1)",
            "swingLift = swingLift + (if stage >= 2 then swingLiftStage else 0)",
        ):
            self.assertIn(s, fn)
        self.assertLess(fn.index("local swingLift = tonumber(CONFIG.swingSlashLift) or 0.10"), fn.index("local swingLiftStage = math.clamp(finiteNumber(CONFIG.swingSlashLiftStage, 0.03), 0, 0.1)"))
        self.assertLess(fn.index("swingLift = swingLift + (if stage >= 2 then swingLiftStage else 0)"), fn.index("point = point + cf.UpVector * swingLift"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
