"""Target 4 rejoin: buildFinds sets the label before the watcher, and take is manual."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass65_pin import *

class T(unittest.TestCase):
    def test_rejoin_label_ready_manual_take(self) -> None:
        doc = report_text(self)
        server = read(SERVER)
        make = between(server, "local function makeFind(g, pos)", "local function clearFinds()")
        build = between(server, "local function buildFinds()", "local watcherTicks = 0")
        self.assertIn('label.Text = g.name .. "  -  " .. g.rank .. " " .. g.rarity', make)
        self.assertIn("makeFind(g, pos)", build)
        self.assertLess(build.index("makeFind(g, pos)"), server.index("watchFinds()", server.index("function Cards.start()")))
        self.assertIn("takeFind(player", server)
        self.assertIn("Nothing may auto-collect", doc)
        self.assertIn("by hand", doc.lower())
        self.assertIn("label must already be correct", doc.lower())

if __name__ == "__main__":
    unittest.main(verbosity=2)
