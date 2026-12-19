"""Target 4 no auto-collect on load: watchFinds only prompts and never calls meet."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass65_pin import *

class T(unittest.TestCase):
    def test_no_auto_collect_on_load(self) -> None:
        doc = report_text(self)
        server = read(SERVER)
        watch = watch_src(server)
        self.assertNotIn("Cards.meet", watch)
        self.assertNotIn("Cards.meet", between(server, "Players.PlayerAdded:Connect", "Players.PlayerRemoving:Connect"))
        start = server[server.index("function Cards.start()"):]
        self.assertNotIn("Cards.meet(player, f.girl.id)", start)
        self.assertIn("setFindPrompt(player, best)", watch)
        self.assertIn("player must take the find by hand", doc.lower())

if __name__ == "__main__":
    unittest.main(verbosity=2)
