"""World pass 4 round 6: BETA FallSave FallControl must guard a missing player."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "FallSave.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "FallSave.luau"


class FallControlNoPlayerTest(unittest.TestCase):
    def test_beta_control_handles_no_player(self) -> None:
        src = BETA.read_text(encoding="utf-8")
        start = src.index("control.OnInvoke = function(action, player)")
        block = src[start:]
        self.assertTrue("if not who then" in block, "beta FallControl needs missing-player guard")
        gstart = block.index("if not who then")
        outer = block.index('if action == "Count" then', block.index('if action == "Count" then', gstart) + 1)
        self.assertLess(gstart, outer, "guard must precede normal Count")
        guard = block[gstart:outer]
        self.assertTrue("return 0" in guard, "Count on no player must return 0")
        self.assertTrue("return nil" in guard, "other actions on no player must return nil")

    def test_control_actions_stay_in_beta_and_map(self) -> None:
        for path in (BETA, MAP):
            src = path.read_text(encoding="utf-8")
            self.assertTrue("control.OnInvoke = function(action, player)" in src, f"{path.name} control handler stays")
            self.assertTrue('elseif action == "Forget" then' in src, f"{path.name} Forget action stays")
            self.assertTrue("control.Parent = game:GetService(\"ServerStorage\")" in src, f"{path.name} control parent stays")


if __name__ == "__main__":
    unittest.main()
