"""Pass 10 round 1: PickaxeClient treats NaN health as dead in the notice and delayed watch."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass10Round01Test(unittest.TestCase):
    def test_nan_health_body_is_dead_for_notice_and_watch(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeClient.luau").read_text(encoding="utf-8"))
        refresh = code[code.index("local function refresh()"):code.index("local watchedChar = nil")]
        added = code[code.index("player.CharacterAdded:Connect(function(char)"):code.index("player.CharacterRemoving:Connect(function()")]
        old_refresh = 'if not char or not hum or (type(hum.Health) == "number" and hum.Health <= 0) then'
        old_added = 'if not hum or (type(hum.Health) == "number" and hum.Health <= 0) then'
        nan_dead = 'if type(hum.Health) == "number" and not (hum.Health > 0) then'
        self.assertIn(old_refresh, refresh)
        self.assertIn(nan_dead, refresh)
        self.assertLess(refresh.index(old_refresh), refresh.index(nan_dead))
        self.assertIn("notice.Visible = false", refresh[refresh.index(nan_dead):])
        self.assertIn(old_added, added)
        self.assertIn(nan_dead, added)
        self.assertLess(added.index(old_added), added.index(nan_dead))
        self.assertLess(added.index(nan_dead), added.index("watch(char)"))


if __name__ == "__main__":
    unittest.main()
