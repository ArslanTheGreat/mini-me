"""Pass 14 round 5: PickaxeClient treats non-number and infinite Health as dead."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass14Round05Test(unittest.TestCase):
    def test_invalid_health_hides_notice_and_skips_watch(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeClient.luau").read_text(encoding="utf-8"))
        refresh = code[code.index("local function refresh()"):code.index("local watchedChar = nil")]
        added = code[code.index("player.CharacterAdded:Connect(function(char)"):code.index("player.CharacterRemoving:Connect(function()")]
        guard = "if type(hum.Health) ~= \"number\" or hum.Health == math.huge or hum.Health == -math.huge then"
        self.assertIn(guard, refresh)
        self.assertIn("notice.Visible = false", refresh[refresh.index(guard):])
        self.assertIn(guard, added)
        self.assertLess(added.index(guard), added.index("watch(char)"))


if __name__ == "__main__":
    unittest.main()
