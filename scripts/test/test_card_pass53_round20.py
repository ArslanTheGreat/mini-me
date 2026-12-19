"""Pass 53 round 20: byte-identical server copies, card style untouched and the pass 53 meet rules."""
from __future__ import annotations
import sys, re, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass53_pin import (
    SERVER, MAP_SERVER, CLIENT, MAP_CLIENT, ART, MAP_ART, read, mirror,
    meet_src, saved_src, watch_src, DUP_GUARD, STRICT_SAVED, STRICT_PARTY, STRICT_SNAP, STRICT_STATE,
    WATCH_GUARD, WATCH_COND,
)


class T(unittest.TestCase):
    def test_pass53_style_copies_and_rules(self) -> None:
        server = read(SERVER)
        client = read(CLIENT)
        art = read(ART)
        mirror(self, SERVER, MAP_SERVER)
        mirror(self, CLIENT, MAP_CLIENT)
        mirror(self, ART, MAP_ART)
        self.assertIn("local MEET_RADIUS = 14", server)
        for token in (DUP_GUARD, STRICT_SAVED, STRICT_PARTY, STRICT_SNAP, STRICT_STATE, WATCH_GUARD, WATCH_COND):
            self.assertIn(token, server, token)
        self.assertIn(DUP_GUARD, meet_src(server))
        self.assertIn(STRICT_SAVED, saved_src(server))
        self.assertIn(WATCH_GUARD, watch_src(server))
        for body in (client, art):
            for banned in ("rainbow", "halo", "glow", "TweenService", "TweenInfo"):
                self.assertNotIn(banned.lower(), body.lower(), banned)
            self.assertNotIn('Instance.new("UITextSizeConstraint")', body)
            for font in re.findall(r"Enum\.Font\.(\w+)", body):
                self.assertTrue(font.startswith("BuilderSans"), font)
        self.assertEqual(art.count("TextScaled = true"), 1)
        self.assertNotIn("Color3.fromRGB(186, 146, 84)", server + client + art)


if __name__ == "__main__":
    unittest.main(verbosity=2)
