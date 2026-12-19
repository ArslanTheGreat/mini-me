"""Pass 57 round 14: the server parents GirlCardRemotes only after all five remotes exist."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass57_pin import SERVER, MAP_SERVER, read, mirror

class T(unittest.TestCase):
    def test_remotes_folder_parented_last(self) -> None:
        src = read(SERVER)
        mirror(self, SERVER, MAP_SERVER)
        start = src[src.index("function Cards.start()"):]
        for name in ("State", "SetParty", "SetMode", "Reveal", "Changed"):
            self.assertLess(start.index('.Name = "%s"' % name), start.index("folder.Parent = ReplicatedStorage"))

if __name__ == "__main__":
    unittest.main(verbosity=2)
