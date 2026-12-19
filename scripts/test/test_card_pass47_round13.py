"""Pass 47 round 13: Refreshing state after rejoin or respawn uses a pcall and keeps the last good state."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass47_pin import ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, SERVER, MAP_SERVER, read, mirror


class T(unittest.TestCase):
    def test_safe_state_fetch(self):
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        block = src[src.index("function refreshAllNow()"):src.index("-- Pass 90: the CARDS button is gone")]
        self.assertIn("local ok, fresh = pcall(function()", block)
        self.assertIn("if not ok or type(fresh) ~= \"table\" then", block)
        task = src[src.index("task.spawn(function()\n\tlocal ok, fresh = pcall(function()"):] if "task.spawn(function()\n\tlocal ok, fresh = pcall(function()" in src else ""
        self.assertTrue(task, "startup state fetch must use pcall")
        ch = src[src.index("player.CharacterAdded:Connect(function()"):]
        self.assertIn("refreshAllNow()", ch[:ch.index("task.spawn(function()")])


if __name__ == "__main__":
    unittest.main(verbosity=2)
