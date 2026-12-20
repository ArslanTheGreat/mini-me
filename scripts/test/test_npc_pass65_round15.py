import unittest
from npc_pass65_helpers import guidance_after_close, guidancehud


class NpcPass65Round15(unittest.TestCase):
    def test_queued_hints_show_one_at_a_time_not_all_at_once(self):
        shown, snapshots = guidance_after_close(["one", "two"])
        self.assertEqual(snapshots[0], (["one"], ["two"], True))
        self.assertEqual(snapshots[1], (["one", "two"], [], True))
        self.assertEqual(shown, ["one", "two"])
        src = guidancehud()
        self.assertIn("task.delay(HINT_SHOW_SECONDS, function()", src)
        self.assertIn("hintBanner.Visible = false hintBusy = false", src)
        self.assertIn("Pass 65 target 3", src)


if __name__ == "__main__":
    unittest.main()
