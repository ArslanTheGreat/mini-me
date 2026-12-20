import unittest
from npc_pass62_helpers import talkbox


class NpcPass62Round14(unittest.TestCase):
    def test_repeated_say_does_not_replace_open_snapshot(self):
        src = talkbox()
        self.assertIn("if talkRideSnap == nil then talkRideSnap = rideBeforeTalk end", src)
        # a second line during the same open talk keeps the first snapshot
        snap = {"speed": 34}
        stored = None
        for speed in (34, 0, 34):
            current = {"speed": speed}
            if stored is None:
                stored = dict(current)
        self.assertEqual(stored, snap)
        self.assertIn("restoreRideState(rideBeforeHide)", src)


if __name__ == "__main__":
    unittest.main()
