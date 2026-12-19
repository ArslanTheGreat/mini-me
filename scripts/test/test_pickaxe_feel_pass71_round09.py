"""Pickaxe feel pass 71 round 09: stage slash forward shift (TEST ONLY)."""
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


class PickaxeFeelPass71Round09Test(unittest.TestCase):
    def test_round_09_swing_forward_stage(self) -> None:
        j = code(JUICE)
        self.assertIn("swingSlashForwardStage = 0.04,", j)
        c = code(CLIENT)
        fn = c[c.index("local function pickaxeHeadPoint"):]
        for s in (
            "local swingForwardStage = math.clamp(finiteNumber(CONFIG.swingSlashForwardStage, 0.04), 0, 0.12)",
            "swingForward = swingForward + (if stage >= 2 then swingForwardStage else 0)",
        ):
            self.assertIn(s, fn)
        self.assertLess(fn.index("local swingForward = tonumber(CONFIG.swingSlashForward) or 0.18"), fn.index("local swingForwardStage = math.clamp(finiteNumber(CONFIG.swingSlashForwardStage, 0.04), 0, 0.12)"))
        self.assertLess(fn.index("swingForward = swingForward + (if stage >= 2 then swingForwardStage else 0)"), fn.index("point = point + cf.LookVector * swingForward"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
