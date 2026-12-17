"""Pass 7 round 17: ToolUse clears a removed player's cooldown and timer tokens."""

from __future__ import annotations

import pathlib
import subprocess
import tempfile
import unittest

from scripts.test import test_map_pass7_round16 as base

ROOT = pathlib.Path(__file__).resolve().parents[2]
TOOLUSE = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "ToolUse.luau"

SPEC_REMOVE = r"""
CLOCK = 100
local p = newPlayer("Clean", 911)
equip(p, { "lantern" })
EQUIPPED[p].lantern = {
  GetAttribute = function(_, key)
    if key == "ToolId" then return "lantern" end
    if key == "Cooldown" then return 5 end
    return nil
  end,
}
ToolUse.start()
local remote = LAST_REMOTE
remote.OnServerEvent:Fire(p, "lantern")
want(#DELAYED == 1, "first use accepted and timer queued, got " .. tostring(#DELAYED))
remote.OnServerEvent:Fire(p, "lantern")
want(#DELAYED == 1, "second tap inside cooldown is ignored, got " .. tostring(#DELAYED))
PlayersMock.PlayerRemoving:Fire(p)
remote.OnServerEvent:Fire(p, "lantern")
want(#DELAYED == 2, "cooldown entry cleared on remove, got " .. tostring(#DELAYED))
want(p:GetAttribute("LanternOn") == true, "rejoined use lights again")
DELAYED[1].fn()
want(p:GetAttribute("LanternOn") == true, "old player timer does not clear the new use")
DELAYED[2].fn()
want(p:GetAttribute("LanternOn") == false, "new timer clears after its full duration")
print("PASS7 R17 REMOVE OK")
"""

SPEC_SECOND_PLAYER = r"""
local a = newPlayer("First", 912)
local b = newPlayer("Second", 913)
equip(a, { "lantern" })
equip(b, { "lantern" })
ToolUse.start()
local remote = LAST_REMOTE
remote.OnServerEvent:Fire(a, "lantern")
remote.OnServerEvent:Fire(b, "lantern")
want(#DELAYED == 2, "two players get one timer each, got " .. tostring(#DELAYED))
PlayersMock.PlayerRemoving:Fire(a)
want(a:GetAttribute("LanternOn") == true, "removing a player does not turn their old state off early")
DELAYED[1].fn()
want(a:GetAttribute("LanternOn") == true, "removed player's old timer is ignored after token cleanup")
want(b:GetAttribute("LanternOn") == true, "other player's timer stays on")
DELAYED[2].fn()
want(b:GetAttribute("LanternOn") == false, "second player timer ends")
print("PASS7 R17 SECOND OK")
"""


class MapPass7Round17(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = TOOLUSE.read_text(encoding="utf-8")

    def test_player_removing_clears_lastuse_and_tokens(self) -> None:
        start = self.raw[self.raw.index("function ToolUse.start()"):]
        block = start[start.index("Players.PlayerRemoving:Connect"):]
        self.assertIn("lastUse[player] = nil", block)
        self.assertIn("useTokens[player] = nil", block)
        self.assertLess(block.index("lastUse[player] = nil"), block.index("useTokens[player] = nil"))

    def run_headless(self, spec: str, marker: str) -> None:
        binary = base.luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = base.SETUP.replace("__SOURCE__", self.raw.rstrip()) + "\n" + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "tooluse717.spec.luau"
            path.write_text(base.SHIM + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_removed_player_can_use_the_tool_again_without_stale_clear(self) -> None:
        self.run_headless(SPEC_REMOVE, "PASS7 R17 REMOVE OK")

    def test_removal_of_one_player_does_not_disturb_another(self) -> None:
        self.run_headless(SPEC_SECOND_PLAYER, "PASS7 R17 SECOND OK")


if __name__ == "__main__":
    unittest.main()
