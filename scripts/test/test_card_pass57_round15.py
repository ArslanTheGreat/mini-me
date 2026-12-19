"""Pass 57 round 15: cold-boot waitForRemotes rejects wrong-class remote children."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass57_pin import CLIENT, MAP_CLIENT, read, mirror, between

class T(unittest.TestCase):
    def test_wait_for_remotes_checks_classes(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        block = between(src, "local function functionOk", "local remotes = waitForRemotes")
        for name in ("State", "SetParty", "Changed", "Reveal"):
            self.assertIn('FindFirstChild("%s")' % name, block)
        self.assertIn('IsA("RemoteFunction")', block)
        self.assertIn('IsA("RemoteEvent")', block)
        for name in ("State", "SetParty"):
            self.assertIn('functionOk(found:FindFirstChild("%s"))' % name, block)
        for name in ("Changed", "Reveal"):
            self.assertIn('eventOk(found:FindFirstChild("%s"))' % name, block)

if __name__ == "__main__":
    unittest.main(verbosity=2)
