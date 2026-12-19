"""Map audit pass 29 round 18: HG_Warp.onTriggered trusts a non-Instance pad and player (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass29Round18(unittest.TestCase):
    def test_on_triggered_pad_player_guard(self) -> None:
        raw = (MAP / "Top" / "HG_Warp.luau").read_text(encoding="utf-8")
        block = raw[raw.index("local function onTriggered(pad, player)"):raw.index("local function setupPad(")]
        self.assertIn('if typeof(pad) ~= "Instance" or not pad:IsA("BasePart") or typeof(player) ~= "Instance" then', block)
        self.assertLess(block.index('typeof(pad) ~= "Instance"'), block.index('pad:GetAttribute("WarpTo")'), block)
        self.assertLess(block.index('typeof(player) ~= "Instance"'), block.index("player.UserId"), block)

if __name__ == "__main__":
    unittest.main()
