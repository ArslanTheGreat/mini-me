"""Pass 57 round 20: TownFolk and Guidance copies keep pass 57 fixes."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass57_helpers as H
class R(unittest.TestCase):
    def test_fix(self):
        for kind in ("TownFolk", "Guidance", "GuidanceHud", "TalkBox", "People"):
            a,b=H.pair(kind)
            self.assertEqual(H.text(a),H.text(b),kind)
        for p in H.pair("TownFolk"):
            self.assertIn("People.walkLoop", H.text(p), p)
        for p in H.pair("People"):
            for needle in (
                'local function turnBody(entry, dt: number, nearest: Vector3?, best: number)',
                'local function facingBlocked(entry, here: Vector3, nearest: Vector3): boolean',
                'not facingBlocked(entry, here, nearest)',
            ):
                self.assertIn(needle, H.text(p), p)
        for p in H.pair("Guidance"):
            for needle in (
                '-- Pass 57 target 3: two Guidance hints can want the same moment.',
                'local HINT_GAP_SECONDS = 3',
                'queueHint(player, npcHintFor(npcSpec, npcInfo))',
            ):
                self.assertIn(needle, H.text(p), p)
if __name__ == "__main__":
    unittest.main()
